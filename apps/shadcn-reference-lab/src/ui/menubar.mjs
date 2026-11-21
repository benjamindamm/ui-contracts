"use client";
import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import * as React from "react";
import { Menu as MenuPrimitive } from "@base-ui/react/menu";
import { Menubar as MenubarPrimitive } from "@base-ui/react/menubar";
import { cn } from "cn";
import { DropdownMenu, DropdownMenuContent, DropdownMenuGroup, DropdownMenuItem, DropdownMenuLabel, DropdownMenuPortal, DropdownMenuRadioGroup, DropdownMenuSeparator, DropdownMenuShortcut, DropdownMenuSub, DropdownMenuSubContent, DropdownMenuSubTrigger, DropdownMenuTrigger, } from "./dropdown-menu.mjs";
import { IconPlaceholder } from "../icon-placeholder.mjs";
function Menubar({ className, ...props }) {
    return (_jsx(MenubarPrimitive, { "data-slot": "menubar", className: cn("cn-menubar flex items-center", className), ...props }));
}
function MenubarMenu({ ...props }) {
    return _jsx(DropdownMenu, { "data-slot": "menubar-menu", ...props });
}
function MenubarGroup({ ...props }) {
    return _jsx(DropdownMenuGroup, { "data-slot": "menubar-group", ...props });
}
function MenubarPortal({ ...props }) {
    return _jsx(DropdownMenuPortal, { "data-slot": "menubar-portal", ...props });
}
function MenubarTrigger({ className, ...props }) {
    return (_jsx(DropdownMenuTrigger, { "data-slot": "menubar-trigger", className: cn("cn-menubar-trigger flex items-center outline-hidden select-none", className), ...props }));
}
function MenubarContent({ className, align = "start", alignOffset = -4, sideOffset = 8, ...props }) {
    return (_jsx(DropdownMenuContent, { "data-slot": "menubar-content", align: align, alignOffset: alignOffset, sideOffset: sideOffset, className: cn("cn-menubar-content cn-menubar-content-logical cn-menu-target cn-menu-translucent", className), ...props }));
}
function MenubarItem({ className, inset, variant = "default", ...props }) {
    return (_jsx(DropdownMenuItem, { "data-slot": "menubar-item", "data-inset": inset, "data-variant": variant, className: cn("cn-menubar-item group/menubar-item", className), ...props }));
}
function MenubarCheckboxItem({ className, children, checked, inset, ...props }) {
    return (_jsxs(MenuPrimitive.CheckboxItem, { "data-slot": "menubar-checkbox-item", "data-inset": inset, className: cn("cn-menubar-checkbox-item relative flex cursor-default items-center outline-hidden select-none data-disabled:pointer-events-none data-disabled:opacity-50 [&_svg]:pointer-events-none [&_svg]:shrink-0", className), checked: checked, ...props, children: [_jsx("span", { className: "cn-menubar-checkbox-item-indicator pointer-events-none absolute flex items-center justify-center", children: _jsx(MenuPrimitive.CheckboxItemIndicator, { children: _jsx(IconPlaceholder, { lucide: "CheckIcon", tabler: "IconCheck", hugeicons: "Tick02Icon", phosphor: "CheckIcon", remixicon: "RiCheckLine" }) }) }), children] }));
}
function MenubarRadioGroup({ ...props }) {
    return _jsx(DropdownMenuRadioGroup, { "data-slot": "menubar-radio-group", ...props });
}
function MenubarRadioItem({ className, children, inset, ...props }) {
    return (_jsxs(MenuPrimitive.RadioItem, { "data-slot": "menubar-radio-item", "data-inset": inset, className: cn("cn-menubar-radio-item relative flex cursor-default items-center outline-hidden select-none data-disabled:pointer-events-none [&_svg]:pointer-events-none [&_svg]:shrink-0", className), ...props, children: [_jsx("span", { className: "cn-menubar-radio-item-indicator pointer-events-none absolute flex items-center justify-center", children: _jsx(MenuPrimitive.RadioItemIndicator, { children: _jsx(IconPlaceholder, { lucide: "CheckIcon", tabler: "IconCheck", hugeicons: "Tick02Icon", phosphor: "CheckIcon", remixicon: "RiCheckLine" }) }) }), children] }));
}
function MenubarLabel({ className, inset, ...props }) {
    return (_jsx(DropdownMenuLabel, { "data-slot": "menubar-label", "data-inset": inset, className: cn("cn-menubar-label", className), ...props }));
}
function MenubarSeparator({ className, ...props }) {
    return (_jsx(DropdownMenuSeparator, { "data-slot": "menubar-separator", className: cn("cn-menubar-separator -mx-1 my-1 h-px", className), ...props }));
}
function MenubarShortcut({ className, ...props }) {
    return (_jsx(DropdownMenuShortcut, { "data-slot": "menubar-shortcut", className: cn("cn-menubar-shortcut ml-auto", className), ...props }));
}
function MenubarSub({ ...props }) {
    return _jsx(DropdownMenuSub, { "data-slot": "menubar-sub", ...props });
}
function MenubarSubTrigger({ className, inset, ...props }) {
    return (_jsx(DropdownMenuSubTrigger, { "data-slot": "menubar-sub-trigger", "data-inset": inset, className: cn("cn-menubar-sub-trigger", className), ...props }));
}
function MenubarSubContent({ className, ...props }) {
    return (_jsx(DropdownMenuSubContent, { "data-slot": "menubar-sub-content", className: cn("cn-menubar-sub-content cn-menu-target cn-menu-translucent", className), ...props }));
}
export { Menubar, MenubarPortal, MenubarMenu, MenubarTrigger, MenubarContent, MenubarGroup, MenubarSeparator, MenubarLabel, MenubarItem, MenubarShortcut, MenubarCheckboxItem, MenubarRadioGroup, MenubarRadioItem, MenubarSub, MenubarSubTrigger, MenubarSubContent, };
