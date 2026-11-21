import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import * as React from "react";
import { cn } from "cn";
import { Collapsible, CollapsibleContent, CollapsibleTrigger, } from "./collapsible.mjs";
import { IconPlaceholder } from "../icon-placeholder.mjs";
function Trace({ className, ...props }) {
    return (_jsx("div", { "data-slot": "trace", className: cn("cn-trace flex w-full min-w-0 flex-col *:has-[>[data-slot=trace-line]]:flex *:has-[>[data-slot=trace-line]]:w-fit *:has-[>[data-slot=trace-line]]:max-w-full *:has-[>[data-slot=trace-line]]:min-w-0 *:has-[>[data-slot=trace-line]]:text-left *:has-[>[data-slot=trace-line]]:outline-none", className), ...props }));
}
function TraceLine({ className, status, ...props }) {
    return (_jsx("span", { "data-slot": "trace-line", "data-status": status, className: cn("cn-trace-line flex w-fit max-w-full min-w-0 items-center text-muted-foreground transition-colors in-[a,button]:cursor-pointer in-[a:hover,button:hover]:text-foreground data-[status=error]:text-destructive data-[status=error]:in-[a:hover,button:hover]:text-destructive data-[status=pending]:opacity-60 data-[status=running]:*:data-[slot=trace-title]:shimmer", className), ...props }));
}
function TraceIcon({ className, ...props }) {
    return (_jsx("span", { "data-slot": "trace-icon", "aria-hidden": "true", className: cn("cn-trace-icon flex shrink-0 items-center justify-center [&_svg]:pointer-events-none", className), ...props }));
}
function TraceTitle({ className, ...props }) {
    return (_jsx("span", { "data-slot": "trace-title", className: cn("cn-trace-title min-w-0 truncate motion-reduce:shimmer-none", className), ...props }));
}
function TraceDescription({ className, ...props }) {
    return (_jsx("span", { "data-slot": "trace-description", className: cn("cn-trace-description shrink-0 text-muted-foreground/70 tabular-nums", className), ...props }));
}
function TraceCollapsible({ className, ...props }) {
    return (_jsx(Collapsible, { "data-slot": "trace-collapsible", className: cn("cn-trace-collapsible flex w-full min-w-0 flex-col", className), ...props }));
}
function TraceCollapsibleTrigger({ className, children, ...props }) {
    return (_jsxs(CollapsibleTrigger, { "data-slot": "trace-collapsible-trigger", className: cn("cn-trace-collapsible-trigger group/trace-collapsible-trigger flex w-fit max-w-full min-w-0 cursor-pointer items-center text-left text-muted-foreground transition-colors outline-none hover:text-foreground has-[[data-status=error]]:text-destructive", className), ...props, children: [children, _jsx(TraceIcon, { className: "transition-transform group-aria-expanded/trace-collapsible-trigger:rotate-90", children: _jsx(IconPlaceholder, { lucide: "ChevronRightIcon", tabler: "IconChevronRight", hugeicons: "ArrowRight01Icon", phosphor: "CaretRightIcon", remixicon: "RiArrowRightSLine" }) })] }));
}
function TraceCollapsibleContent({ className, children, ...props }) {
    return (_jsx(CollapsibleContent, { "data-slot": "trace-collapsible-content", className: "cn-trace-collapsible-content h-(--collapsible-panel-height) min-w-0 overflow-hidden transition-[height] data-ending-style:h-0 data-starting-style:h-0", ...props, children: _jsx("div", { "data-slot": "trace-collapsible-content-inner", className: cn("cn-trace-collapsible-content-inner min-w-0 wrap-break-word text-muted-foreground", className), children: children }) }));
}
export { Trace, TraceLine, TraceIcon, TraceTitle, TraceDescription, TraceCollapsible, TraceCollapsibleTrigger, TraceCollapsibleContent, };
