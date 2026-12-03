-- LIFE CRAFT: пользователи, прогресс и RLS.
-- Стандартный PostgreSQL + Supabase auth; применяется штатной миграцией Lovable Cloud.
-- Таблицы контента сюда не входят: курсы и главы лежат в public/content.
--
-- Применение: Lovable Cloud → Database → Migrations (или SQL-редактор), один раз.
-- Не редактируйте supabase/migrations/ вручную (см. AGENTS.md).

begin;

create table if not exists public.profiles (
  id uuid primary key references auth.users (id) on delete cascade,
  display_name text,
  consent_at timestamptz,
  created_at timestamptz not null default now()
);

alter table public.profiles add column if not exists consent_at timestamptz;

create table if not exists public.enrollments (
  user_id uuid not null references auth.users (id) on delete cascade,
  course_slug text not null,
  last_chapter text,
  updated_at timestamptz not null default now(),
  primary key (user_id, course_slug)
);

create table if not exists public.chapter_progress (
  user_id uuid not null references auth.users (id) on delete cascade,
  course_slug text not null,
  chapter_slug text not null,
  completed_at timestamptz not null default now(),
  primary key (user_id, course_slug, chapter_slug)
);

create index if not exists chapter_progress_user_course_idx
  on public.chapter_progress (user_id, course_slug);

alter table public.profiles enable row level security;
alter table public.enrollments enable row level security;
alter table public.chapter_progress enable row level security;

alter table public.profiles force row level security;
alter table public.enrollments force row level security;
alter table public.chapter_progress force row level security;

drop policy if exists "profiles: read own" on public.profiles;
create policy "profiles: read own" on public.profiles
  for select using (auth.uid() = id);
drop policy if exists "profiles: update own" on public.profiles;
create policy "profiles: update own" on public.profiles
  for update using (auth.uid() = id) with check (auth.uid() = id);

drop policy if exists "enrollments: read own" on public.enrollments;
create policy "enrollments: read own" on public.enrollments
  for select using (auth.uid() = user_id);
drop policy if exists "enrollments: insert own" on public.enrollments;
create policy "enrollments: insert own" on public.enrollments
  for insert with check (auth.uid() = user_id);
drop policy if exists "enrollments: update own" on public.enrollments;
create policy "enrollments: update own" on public.enrollments
  for update using (auth.uid() = user_id) with check (auth.uid() = user_id);
drop policy if exists "enrollments: delete own" on public.enrollments;
create policy "enrollments: delete own" on public.enrollments
  for delete using (auth.uid() = user_id);

drop policy if exists "chapter_progress: read own" on public.chapter_progress;
create policy "chapter_progress: read own" on public.chapter_progress
  for select using (auth.uid() = user_id);
drop policy if exists "chapter_progress: insert own" on public.chapter_progress;
create policy "chapter_progress: insert own" on public.chapter_progress
  for insert with check (auth.uid() = user_id);
drop policy if exists "chapter_progress: update own" on public.chapter_progress;
create policy "chapter_progress: update own" on public.chapter_progress
  for update using (auth.uid() = user_id) with check (auth.uid() = user_id);
drop policy if exists "chapter_progress: delete own" on public.chapter_progress;
create policy "chapter_progress: delete own" on public.chapter_progress
  for delete using (auth.uid() = user_id);

-- Анонимный ключ не должен читать таблицы даже при ошибке в политике.
do $$
begin
  execute 'revoke all on public.profiles, public.enrollments, public.chapter_progress from anon';
  execute 'grant select, insert, update, delete on public.profiles, public.enrollments, public.chapter_progress to authenticated';
exception
  when undefined_object then null; -- роли anon/authenticated есть только в Supabase
end;
$$;

-- Профиль создаётся автоматически; согласие фиксируется из метаданных входа.
create or replace function public.handle_new_user()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  insert into public.profiles (id, display_name, consent_at)
  values (
    new.id,
    new.raw_user_meta_data ->> 'display_name',
    case
      when new.raw_user_meta_data ->> 'consent' = 'true'
        then coalesce((new.raw_user_meta_data ->> 'consent_at')::timestamptz, now())
      else null
    end
  )
  on conflict (id) do nothing;
  return new;
end;
$$;

drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function public.handle_new_user();

-- Один вызов на открытие главы: обновляет «продолжить чтение».
create or replace function public.touch_course(p_course_slug text, p_chapter_slug text)
returns void
language sql
security invoker
set search_path = public
as $$
  insert into public.enrollments (user_id, course_slug, last_chapter, updated_at)
  values (auth.uid(), p_course_slug, p_chapter_slug, now())
  on conflict (user_id, course_slug) do update
    set last_chapter = excluded.last_chapter,
        updated_at = now()
    where enrollments.last_chapter is distinct from excluded.last_chapter;
$$;

-- Один вызов на отметку главы: прогресс + «продолжить чтение».
create or replace function public.complete_chapter(p_course_slug text, p_chapter_slug text)
returns void
language plpgsql
security invoker
set search_path = public
as $$
begin
  insert into public.chapter_progress (user_id, course_slug, chapter_slug)
  values (auth.uid(), p_course_slug, p_chapter_slug)
  on conflict (user_id, course_slug, chapter_slug) do nothing;

  perform public.touch_course(p_course_slug, p_chapter_slug);
end;
$$;

-- Один запрос на вход: возвращает весь прогресс пользователя.
create or replace function public.get_my_progress()
returns jsonb
language sql
stable
security invoker
set search_path = public
as $$
  select jsonb_build_object(
    'chapters', coalesce(
      (select jsonb_agg(jsonb_build_object(
        'course_slug', course_slug,
        'chapter_slug', chapter_slug
      )) from public.chapter_progress where user_id = auth.uid()),
      '[]'::jsonb
    ),
    'enrollments', coalesce(
      (select jsonb_agg(jsonb_build_object(
        'course_slug', course_slug,
        'last_chapter', last_chapter
      )) from public.enrollments where user_id = auth.uid()),
      '[]'::jsonb
    )
  );
$$;

-- Перенос локальных отметок в облако одним запросом.
create or replace function public.merge_chapters(p_entries jsonb)
returns void
language sql
security invoker
set search_path = public
as $$
  insert into public.chapter_progress (user_id, course_slug, chapter_slug, completed_at)
  select
    auth.uid(),
    entry ->> 'course_slug',
    entry ->> 'chapter_slug',
    coalesce((entry ->> 'completed_at')::timestamptz, now())
  from jsonb_array_elements(coalesce(p_entries, '[]'::jsonb)) as entry
  where auth.uid() is not null
    and entry ->> 'course_slug' is not null
    and entry ->> 'chapter_slug' is not null
  on conflict (user_id, course_slug, chapter_slug) do nothing;
$$;

-- Экспорт данных пользователя (152-ФЗ, переносимость).
create or replace function public.export_my_data()
returns jsonb
language sql
stable
security invoker
set search_path = public
as $$
  select jsonb_build_object(
    'exported_at', now(),
    'profile', (
      select to_jsonb(profile)
      from (select id, display_name, consent_at, created_at
            from public.profiles where id = auth.uid()) as profile
    ),
    'chapters', coalesce(
      (select jsonb_agg(to_jsonb(row))
       from (select course_slug, chapter_slug, completed_at
             from public.chapter_progress where user_id = auth.uid()) as row),
      '[]'::jsonb
    ),
    'enrollments', coalesce(
      (select jsonb_agg(to_jsonb(row))
       from (select course_slug, last_chapter, updated_at
             from public.enrollments where user_id = auth.uid()) as row),
      '[]'::jsonb
    )
  );
$$;

-- Удаление прогресса по запросу пользователя.
create or replace function public.delete_my_progress()
returns void
language sql
security invoker
set search_path = public
as $$
  delete from public.chapter_progress where user_id = auth.uid();
  delete from public.enrollments where user_id = auth.uid();
$$;

do $$
begin
  execute 'revoke all on function public.touch_course(text, text) from anon';
  execute 'revoke all on function public.complete_chapter(text, text) from anon';
  execute 'revoke all on function public.get_my_progress() from anon';
  execute 'revoke all on function public.merge_chapters(jsonb) from anon';
  execute 'revoke all on function public.export_my_data() from anon';
  execute 'revoke all on function public.delete_my_progress() from anon';
  execute 'grant execute on function public.touch_course(text, text) to authenticated';
  execute 'grant execute on function public.complete_chapter(text, text) to authenticated';
  execute 'grant execute on function public.get_my_progress() to authenticated';
  execute 'grant execute on function public.merge_chapters(jsonb) to authenticated';
  execute 'grant execute on function public.export_my_data() to authenticated';
  execute 'grant execute on function public.delete_my_progress() to authenticated';
exception
  when undefined_object then null;
end;
$$;

commit;
