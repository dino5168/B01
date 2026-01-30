# GitHub Copilot Instructions for AI Agents

## 1. Project Overview
This project is a full-stack application using **Python** for backend services and **React + Tailwind CSS** for frontend.  
Key architectural points:
- **Backend (Python)**:
  - Main entry: `app/main.py`
  - Structure: modular services under `app/services/`, utilities under `app/utils/`
  - Database access through `app/db/`, uses SQLAlchemy for ORM
- **Frontend (React + Tailwind CSS)**:
  - Components: `src/components/`  
  - Pages: `src/pages/`  
  - Styling: Tailwind classes, with `src/styles/globals.css` for base styles
- **Communication**:
  - Backend API is REST-based, endpoints defined in `app/api/`
  - Frontend fetches data via `fetch` or `axios` in `/src/services/api.js`

## 2. Development Workflow

### 2.1 Setup
- Python dependencies: `pip install -r requirements.txt`
- Node dependencies: `npm install` or `yarn`
- Environment variables: `.env` in project root

### 2.2 Running Locally
- Backend: `uvicorn app.main:app --reload`
- Frontend: `npm run dev` (runs on `localhost:3000`)

### 2.3 Testing
- Python: `pytest tests/`  
- Frontend: `npm test` (Jest + React Testing Library)  
- Coverage check: `pytest --cov=app tests/`

### 2.4 Debugging
- Backend: Use VSCode Python debugger or add `print` / `logging` statements  
- Frontend: Use browser DevTools or `console.log`

## 3. Coding Conventions

### 3.1 Python
- Follows **PEP8**; use `black` for formatting
- Service modules in `app/services/` should be stateless where possible
- API routes in `app/api/` should include proper error handling and response schemas

### 3.2 React + Tailwind
- Functional components only, with hooks for state and side-effects
- Tailwind utility-first classes; minimal custom CSS
- Shared UI components in `src/components/ui/` should be reusable and composable
- Fetching data via `/src/services/api.js` only; avoid inline fetch calls

### 3.3 File Naming & Structure
- Python: `snake_case.py`  
- React: `PascalCase.jsx` for components  
- Tests mirror source directories under `tests/`

## 4. Patterns & Best Practices
- Backend: Use dependency injection for services in `app/services/`
- Frontend: Prefer `useEffect` + `useState` for data fetching, memoize heavy components
- Reusable utility functions go into `app/utils/` (backend) or `src/utils/` (frontend)
- API errors handled centrally in `/src/services/api.js`

## 5. Integration Points
- External APIs are wrapped in service modules (`app/services/external_api.py` or `src/services/api.js`)
- Database operations centralized in `app/db/`
- Environment-specific settings are loaded from `.env`

## 6. AI Agent Guidelines
- Always follow project file structure and naming conventions
- Use existing patterns for component composition and API interaction
- For any new feature:
  - Check `src/components/` for existing UI patterns  
  - Check `app/services/` for backend service patterns
- Avoid introducing new state management libraries; stick to React hooks for frontend state

