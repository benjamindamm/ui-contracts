import { jsx as _jsx } from "react/jsx-runtime";
import { cn } from "cn";
function Skeleton({ className, ...props }) {
    return (_jsx("div", { "data-slot": "skeleton", className: cn("cn-skeleton animate-pulse", className), ...props }));
}
export { Skeleton };
