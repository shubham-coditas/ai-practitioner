import { NavLink, Outlet } from 'react-router-dom';
import { useAuth } from '@/auth/AuthProvider';

const NAV = [{ to: '/', label: 'Today', permission: 'dashboard.view' }];

export function AppShell() {
  const { session, can, logout } = useAuth();
  return (
    <>
      <a className="skip-link" href="#main">Skip to main content</a>
      <div className="app">
        <aside className="sidebar" aria-label="Primary">
          <div className="sidebar__brand">
            <span className="sidebar__product">Interview Portal</span>
          </div>
          <nav>
            <ul className="nav">
              {NAV.filter((n) => can(n.permission)).map((n) => (
                <li key={n.to}>
                  <NavLink className="nav__link" to={n.to} end>{n.label}</NavLink>
                </li>
              ))}
            </ul>
          </nav>
        </aside>
        <header className="topbar">
          <div className="topbar__actions">
            <span>{session?.user.full_name}</span>
            <button className="btn btn--ghost" onClick={() => void logout()}>Sign out</button>
          </div>
        </header>
        <main id="main" className="main">
          <Outlet />
        </main>
      </div>
    </>
  );
}
