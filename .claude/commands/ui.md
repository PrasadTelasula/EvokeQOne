---
description: Build UI components, pages, or forms with ShadCN and TypeScript
argument-hint: <action> <component-name> [type] [options]
allowed-tools: Read, Write, Edit, Bash, Glob
---

Build, test, or style UI components and pages.

**Actions:** component | page | form | test | style

**Usage:**
- `/ui component TeamCard public` - Create component
- `/ui page Dashboard admin` - Create page with routing
- `/ui form LoginForm admin` - Create form with validation
- `/ui test TeamCard` - Generate tests
- `/ui style TeamCard` - Add responsive styling

**Arguments:** $ARGUMENTS

Based on the action:

1. **component** - Create:
   - Component in `frontend/src/components/{type}/{name}.tsx`
   - TypeScript interfaces
   - Use ShadCN components
   - Responsive with Tailwind
   - Add to index if needed

2. **page** - Create:
   - Page component in `frontend/src/pages/{name}.tsx`
   - Route in `frontend/src/routes/`
   - Layout wrapper
   - SEO meta tags
   - Loading/error states

3. **form** - Create:
   - Form component with React Hook Form
   - Zod validation schema
   - Error handling
   - Submit logic
   - Accessibility attributes

4. **test** - Generate:
   - Unit tests with React Testing Library
   - Test rendering and interactions
   - Test error states
   - Run tests with `npm run test`

5. **style** - Add/update:
   - Responsive breakpoints
   - Hover/focus states
   - Animations with Framer Motion
   - Dark mode support (if applicable)

If ShadCN component needed, add with:
`npx shadcn-ui@latest add [component]`

Check FOLDER_STRUCTURE.md for component organization.

Report what was created and show preview.
