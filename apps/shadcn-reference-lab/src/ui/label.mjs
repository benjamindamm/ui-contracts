"use client";
import { jsx as _jsx } from "react/jsx-runtime";
import * as React from "react";
import { cn } from "cn";
function Label({ className, ...props }) {
    return (_jsx("label", { "data-slot": "label", className: cn("cn-label flex items-center select-none group-data-[disabled=true]:pointer-events-none peer-disabled:cursor-not-allowed", className), ...props }));
}
export { Label };
