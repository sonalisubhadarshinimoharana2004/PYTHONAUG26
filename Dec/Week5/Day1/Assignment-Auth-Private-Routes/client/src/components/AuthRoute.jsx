import { Navigate, Outlet } from "react-router-dom";

function AuthRoute() {
  const token = localStorage.getItem("token");

  return token ? <Navigate to="/dashboard" replace /> : <Outlet />;
}

export default AuthRoute;
