import {createElement} from 'react';import * as icons from 'lucide-react';
// Equivalent to shadcn registry's Lucide selection, without the registry site's icon-family picker.
export function IconPlaceholder({lucide,tabler,hugeicons,phosphor,remixicon,...props}){const Icon=icons[lucide];if(!Icon)throw new Error('Unknown pinned Lucide icon '+lucide);return createElement(Icon,props);}
