import { jsx as _jsx } from "react/jsx-runtime";
import { cn } from "cn";
import { IconPlaceholder } from "../icon-placeholder.mjs";
function Spinner({ className, ...props }) {
    return (_jsx(IconPlaceholder, { lucide: "Loader2Icon", tabler: "IconLoader", hugeicons: "Loading03Icon", phosphor: "SpinnerIcon", remixicon: "RiLoaderLine", "data-slot": "spinner", role: "status", "aria-label": "Loading", className: cn("size-4 animate-spin", className), ...props }));
}
export { Spinner };
