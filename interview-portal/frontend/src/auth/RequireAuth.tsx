import { Navigate, Outlet, useLocation } from 'react-router-dom';
import { useAuth } from './AuthProvider';

export function RequireAuth({ permission }: { permission?: string }) {
  const { session, loading, can } = useAuth();
  const location = useLocation();
  if (loading) return <p role="status">Loading…</p>;
  if (!session) return <Navigate to="/login" replace state={{ from: location.pathname }} />;
  if (permission && !can(permission)) return <Navigate to="/forbidden" replace />;
  return <Outlet />;
}
