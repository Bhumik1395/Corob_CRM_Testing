import { createContext, useContext } from "react";

export const ExpandedContext = createContext(false);

/** True when rendered inside a Card that is popped out to full screen. */
export const useExpanded = () => useContext(ExpandedContext);

/** Normal height in the grid, nearly the full screen when the Card is expanded. */
export function useChartHeight(normal: number): number | string {
    return useExpanded() ? "calc(100vh - 170px)" : normal;
}