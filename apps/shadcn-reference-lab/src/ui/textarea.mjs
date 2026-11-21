import { jsx as _jsx } from "react/jsx-runtime";
import * as React from "react";
import { cn } from "cn";
function Textarea({ className, ...props }) {
    return (_jsx("textarea", { "data-slot": "textarea", className: cn("cn-textarea flex field-sizing-content min-h-16 w-full outline-none placeholder:text-muted-foreground disabled:cursor-not-allowed disabled:opacity-50", className), ...props }));
}
export { Textarea };
