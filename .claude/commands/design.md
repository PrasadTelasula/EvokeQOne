---
name: design
description: Create wireframes, mockups, design systems, and UI prototypes. Auto-invokes ui-designer agent.
---

You help with UI/UX design tasks for the QA Team Portal.

## Usage

```bash
/design <action> [target] [options]
```

## Actions

### `wireframe <page>`
Create ASCII wireframe for a page or component

**Example:**
```bash
/design wireframe HomePage
/design wireframe AdminDashboard
/design wireframe TeamMemberCard
```

**What it does:**
- Creates text-based wireframe layout
- Defines component structure
- Specifies responsive breakpoints
- Documents user interactions

---

### `mockup <page>`
Create high-fidelity design mockup with Tailwind CSS

**Example:**
```bash
/design mockup LoginPage
/design mockup TeamGrid
```

**What it does:**
- Generates complete React component with Tailwind
- Applies design system colors and typography
- Implements responsive design
- Adds accessibility features

---

### `design-system`
Generate or update the design system configuration

**Example:**
```bash
/design design-system
/design design-system --colors
/design design-system --typography
```

**What it does:**
- Creates/updates `tailwind.config.ts`
- Defines color palette (primary, secondary, semantic)
- Sets typography scales
- Configures spacing and breakpoints
- Documents design tokens

---

### `prototype <flow>`
Create interactive prototype flow

**Example:**
```bash
/design prototype login-flow
/design prototype team-member-crud
```

**What it does:**
- Maps out user journey
- Creates flow diagram
- Identifies all screens/states
- Documents interactions and transitions

---

### `component <name>`
Design and implement a reusable UI component

**Example:**
```bash
/design component Button
/design component Card
/design component Modal
```

**What it does:**
- Creates component with variants
- Implements accessibility (ARIA, keyboard nav)
- Adds responsive behavior
- Includes usage examples

---

### `layout <page>`
Design page layout structure

**Example:**
```bash
/design layout AdminDashboard
/design layout HomePage
```

**What it does:**
- Creates layout component
- Implements responsive grid
- Defines content areas
- Sets up navigation structure

---

## Common Workflows

### 1. Start New Page Design
```bash
# Step 1: Create wireframe
/design wireframe TeamMembersPage

# Step 2: Create mockup
/design mockup TeamMembersPage

# Step 3: Implement layout
/design layout TeamMembersPage
```

### 2. Build Design System
```bash
# Create complete design system
/design design-system

# Then create core components
/design component Button
/design component Card
/design component Input
```

### 3. Design User Flow
```bash
# Create flow diagram
/design prototype authentication-flow

# Design each screen
/design mockup LoginPage
/design mockup RegisterPage
/design mockup PasswordResetPage
```

## What Gets Created

Depending on the action:

- **Wireframes**: Markdown with ASCII art layout
- **Mockups**: Fully functional React components
- **Design System**: `tailwind.config.ts`, CSS variables
- **Prototypes**: Flow diagrams and screen definitions
- **Components**: Reusable UI components with docs
- **Layouts**: Page layout components

## Agent Invoked

This command automatically invokes the **ui-designer** agent with expertise in:
- Tailwind CSS and ShadCN UI
- Responsive design patterns
- WCAG 2.1 AA accessibility
- Design system creation
- User experience best practices

## Examples

### Example 1: Design Homepage
```bash
/design wireframe HomePage
```

**Output:**
```
# HomePage Wireframe

┌─────────────────────────────────────────┐
│  Header (Logo + Navigation)             │
├─────────────────────────────────────────┤
│                                         │
│  Hero Section                           │
│  - Heading                              │
│  - Subtitle                             │
│  - CTA Button                           │
│                                         │
├─────────────────────────────────────────┤
│  Team Section                           │
│  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐  │
│  │      │ │      │ │      │ │      │  │
│  │ Card │ │ Card │ │ Card │ │ Card │  │
│  │      │ │      │ │      │ │      │  │
│  └──────┘ └──────┘ └──────┘ └──────┘  │
├─────────────────────────────────────────┤
│  Footer                                 │
└─────────────────────────────────────────┘

Responsive Breakpoints:
- Mobile (< 768px): Single column
- Tablet (768-1024px): 2 columns
- Desktop (> 1024px): 4 columns
```

### Example 2: Create Design System
```bash
/design design-system
```

**Creates:**
- `frontend/tailwind.config.ts` with full theme
- `frontend/src/index.css` with CSS variables
- Design token documentation

### Example 3: Design Component
```bash
/design component TeamCard
```

**Creates:**
```typescript
// frontend/src/components/TeamCard.tsx
export const TeamCard = ({ member }) => {
  return (
    <Card className="group hover:shadow-lg transition-all">
      <CardHeader>
        <img
          src={member.photo}
          alt={member.name}
          className="w-full aspect-square object-cover rounded-t-lg"
        />
      </CardHeader>
      <CardContent>
        <h3 className="font-heading text-xl font-bold">
          {member.name}
        </h3>
        <p className="text-primary-600">{member.role}</p>
      </CardContent>
    </Card>
  )
}
```

## Tips

- Start with wireframes before mockups
- Use design-system first to establish consistency
- Test responsive behavior on all breakpoints
- Ensure WCAG 2.1 AA compliance
- Document component variants and usage

## Related Commands

- `/ui component` - Implement UI component
- `/ui page` - Create full page
- `/test component` - Test component
