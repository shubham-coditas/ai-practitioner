import { useAuth } from '@/auth/AuthProvider';

export function DashboardPage() {
  const { session } = useAuth();
  return (
    <>
      <h1>Welcome, {session?.user.full_name}</h1>
      <p>Roles: {session?.roles.join(', ') || 'none'}</p>
    </>
  );
}
