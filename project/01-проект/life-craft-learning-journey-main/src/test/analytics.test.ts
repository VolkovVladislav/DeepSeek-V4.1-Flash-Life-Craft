import { describe, expect, it } from "vitest";

import {
  analyticsConfigured,
  getConsent,
  parseUtm,
  sanitizeProps,
  setConsent,
  track,
} from "@/lib/analytics";

describe("аналитика", () => {
  it("по умолчанию выключена и не отправляет события", () => {
    expect(analyticsConfigured).toBe(false);
    expect(() => track("page_view", { path: "/" })).not.toThrow();
  });

  it("разбирает UTM и отбрасывает лишние параметры", () => {
    const utm = parseUtm("?utm_source=telegram&utm_medium=social&foo=bar&utm_campaign=launch");
    expect(utm).toEqual({ utm_source: "telegram", utm_medium: "social", utm_campaign: "launch" });
  });

  it("очищает props: только безопасные ключи и короткие значения", () => {
    const props = sanitizeProps({
      course: "read-people",
      "bad key": "x",
      email: "a@b.c",
      count: 3,
      flag: true,
      long: "x".repeat(300),
    });
    expect(props["bad key"]).toBeUndefined();
    expect(props["course"]).toBe("read-people");
    expect(props["count"]).toBe(3);
    expect(props["flag"]).toBe(true);
    expect(String(props["long"]).length).toBe(200);
  });

  it("хранит решение пользователя", () => {
    expect(getConsent()).toBeNull();
    setConsent("denied");
    expect(getConsent()).toBe("denied");
    setConsent("granted");
    expect(getConsent()).toBe("granted");
    window.localStorage.clear();
  });
});
