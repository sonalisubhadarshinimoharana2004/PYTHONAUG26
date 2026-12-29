import { Outlet } from "react-router-dom";
import Sidebar from "../components/Sidebar";

function AdminLayout() {
  return (
    <div>
      <header>
        <h2>Admin Navbar</h2>
      </header>

      <div style={{ display: "flex", gap: "30px" }}>
        <Sidebar />

        <main>
          <Outlet />
        </main>
      </div>
    </div>
  );
}

export default AdminLayout;
