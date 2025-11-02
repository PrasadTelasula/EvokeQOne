# QA Team Portal - Frontend

Modern React + TypeScript frontend for the QA Team Portal built with Vite, ShadCN UI, and Tailwind CSS.

## Tech Stack

- **React 19** - UI Library
- **TypeScript** - Type Safety
- **Vite** - Build Tool
- **Tailwind CSS** - Styling
- **ShadCN UI** - Component Library
- **React Router** - Routing
- **Axios** - HTTP Client
- **React Hook Form** - Form Management
- **Zod** - Schema Validation
- **Vitest** - Unit Testing
- **Playwright** - E2E Testing

## Getting Started

### Prerequisites

- Node.js 18+ and npm

### Installation

```bash
# Install dependencies
npm install

# Copy environment variables
cp .env.example .env

# Start development server
npm run dev
```

The application will be available at http://localhost:5173

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint
- `npm run type-check` - Run TypeScript type checking
- `npm run test` - Run unit tests with Vitest
- `npm run test:ui` - Run tests with UI
- `npm run test:coverage` - Run tests with coverage report
- `npm run e2e` - Run E2E tests with Playwright
- `npm run e2e:ui` - Run E2E tests with UI

## Project Structure

```
src/
├── components/          # React components
│   ├── ui/             # ShadCN UI components
│   ├── layout/         # Layout components
│   ├── public/         # Public page components
│   ├── admin/          # Admin portal components
│   └── shared/         # Shared components
├── pages/              # Route pages
├── services/           # API services
├── hooks/              # Custom hooks
├── contexts/           # React contexts
├── types/              # TypeScript types
├── utils/              # Utility functions
├── routes/             # Route configuration
└── lib/                # Library utilities
```

## Environment Variables

See `.env.example` for required environment variables:

- `VITE_API_BASE_URL` - Backend API URL
- `VITE_APP_NAME` - Application name
- `VITE_FILE_UPLOAD_MAX_SIZE` - Max file upload size in bytes

## Features

### Public Features
- Team member directory
- Latest updates feed
- QA tools catalog
- Training resources
- Research topics

### Admin Features
- Secure authentication with JWT
- Dashboard with statistics
- Content management (CRUD)
- File upload management
- User management
- Audit logs

## Adding ShadCN Components

```bash
npx shadcn@latest add [component-name]
```

Available components: https://ui.shadcn.com/docs/components

## Development Guidelines

### Component Structure
- Use functional components with TypeScript
- Define prop interfaces
- Use ShadCN components when possible
- Follow mobile-first responsive design
- Add proper accessibility attributes

### Styling
- Use Tailwind utility classes
- Follow consistent spacing (4px, 8px, 16px, 24px, 32px)
- Use theme colors from CSS variables
- Responsive breakpoints: sm (640px), md (768px), lg (1024px), xl (1280px)

### State Management
- Use React Context for global state
- Use custom hooks for reusable logic
- Keep component state local when possible

### API Integration
- Use the centralized Axios instance from `services/api.ts`
- Handle loading and error states
- Use TypeScript types for API responses

### Testing
- Write unit tests for components
- Test user interactions
- Mock API calls
- Aim for 70%+ code coverage

## Code Quality

- ESLint for linting
- TypeScript strict mode enabled
- No `any` types unless absolutely necessary
- Consistent code formatting

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Accessibility

- WCAG 2.1 AA compliance
- Keyboard navigation support
- Screen reader compatible
- Proper ARIA labels
- Focus indicators

## Performance Targets

- Initial page load: < 3 seconds
- Time to Interactive: < 5 seconds
- Lighthouse score: > 90

## Contributing

1. Create feature branch from `main`
2. Make changes following guidelines
3. Write tests for new features
4. Run linting and tests
5. Submit pull request

## License

Proprietary - Evoke Technologies
