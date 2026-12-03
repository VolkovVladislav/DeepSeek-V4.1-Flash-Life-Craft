import { fullStats } from "./full/stats";

// Лёгкие общие данные и функции каталога. Этот модуль подключают шапка, подвал и карточки
// на каждой странице, поэтому сюда нельзя импортировать список курсов или программы.

export type Category = { slug: string; title: string; hook: string; icon: string };
export type Course = {
  slug: string;
  title: string;
  subtitle: string;
  category: string;
  duration: string;
  lessons: number;
  price: number;
  level: string;
  rating: number;
  students: number;
};

export const categories: Category[] = [
  {
    slug: "psychology",
    title: "Люди насквозь",
    hook: "Что выдают взгляд, пауза и жест",
    icon: "Brain",
  },
  {
    slug: "communication",
    title: "Говорить так, чтобы слушали",
    hook: "Этикет, манеры и умение договариваться",
    icon: "MessagesSquare",
  },
  {
    slug: "finance",
    title: "Куда уходят деньги",
    hook: "Бюджет, накопления и ловушки потребления",
    icon: "Coins",
  },
  {
    slug: "survival",
    title: "Там, где нет связи",
    hook: "Навыки на случай, когда всё пошло не по плану",
    icon: "Compass",
  },
  {
    slug: "thinking",
    title: "Мозг хитрее вас",
    hook: "Почему восприятие реальности ошибается",
    icon: "Lightbulb",
  },
  {
    slug: "art",
    title: "Искусство не молчит",
    hook: "Как понимать картины, здания и кино",
    icon: "Palette",
  },
  {
    slug: "science",
    title: "Вселенная наизнанку",
    hook: "Космос, аномалии и научные загадки",
    icon: "Atom",
  },
  {
    slug: "tech",
    title: "Машины думают вслух",
    hook: "Нейросети для работы, учёбы и творчества",
    icon: "Cpu",
  },
  {
    slug: "life-skills",
    title: "Взрослый без инструкции",
    hook: "Умения, которым не учат в школе",
    icon: "Wrench",
  },
  {
    slug: "travel",
    title: "Мир без путеводителя",
    hook: "Планета как учебник, а не как фотостена",
    icon: "Globe2",
  },
  {
    slug: "health",
    title: "Тело, которое слушают",
    hook: "Сон, привычки и энергия без насилия над собой",
    icon: "HeartPulse",
  },
  {
    slug: "hobby",
    title: "Увлечение не для галочки",
    hook: "Хобби, которые затягивают всерьёз",
    icon: "Sparkles",
  },
  {
    slug: "pets",
    title: "Кто живёт у вас дома",
    hook: "Как понять кошку, собаку и того, кто погрыз провод",
    icon: "PawPrint",
  },
  {
    slug: "earth",
    title: "Земля под ногами",
    hook: "Почва, климат, океаны и след, который мы оставляем",
    icon: "Mountain",
  },
  {
    slug: "time",
    title: "Сутки длиннее, чем кажутся",
    hook: "Как успевать главное и не быть рабом календаря",
    icon: "Hourglass",
  },
  {
    slug: "food",
    title: "Что вы едите на самом деле",
    hook: "Почему после одного и того же обеда одному хорошо, а другого мутит",
    icon: "Utensils",
  },
];

export type ProgramModule = { title: string; text: string; lessons?: string[] };

export const weeksLabel = (n: number) =>
  `${n} ${n % 10 === 1 && n % 100 !== 11 ? "неделя" : n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20) ? "недели" : "недель"}`;

export const hasFullText = (slug: string) => Object.hasOwn(fullStats, slug);

export const coursesLabel = (n: number) =>
  `${n} ${
    n % 10 === 1 && n % 100 !== 11
      ? "курс"
      : n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20)
        ? "курса"
        : "курсов"
  }`;

export function chaptersLabel(n: number): string {
  const value = Math.abs(n);
  const last = value % 10;
  const lastTwo = value % 100;
  const word =
    lastTwo >= 11 && lastTwo <= 14
      ? "глав"
      : last === 1
        ? "глава"
        : last >= 2 && last <= 4
          ? "главы"
          : "глав";
  return `${n} ${word}`;
}

export const rub = (n: number) => n.toLocaleString("ru-RU") + " ₽";

// Пока у платформы нет подтверждённых авторских профилей, автором указывается редакция.
export const teacherFor = (_c: Course) => ({
  name: "Редакция LIFE CRAFT",
  role: "Авторы-практики и редакторы платформы",
});
