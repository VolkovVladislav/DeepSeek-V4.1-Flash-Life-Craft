import { createRouter } from "@tanstack/react-router";
import { routeTree } from "./routeTree.gen";

export const getRouter = () => {
  return createRouter({
    routeTree,
    scrollRestoration: true,
    // Префетч по намерению (hover/touch): переходы по ссылкам заметно быстрее.
    defaultPreload: "intent",
  });
};
