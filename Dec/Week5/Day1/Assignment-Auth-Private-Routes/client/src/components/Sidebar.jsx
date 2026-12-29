import { Link } from "react-router-dom";

function Sidebar() {
  return (
    <aside>
      <h2>Admin Panel</h2>

      <ul>
        <li><Link to="/dashboard">Dashboard</Link></li>
        <li><Link to="/users">Users</Link></li>
      </ul>
    </aside>
  );
}

export default Sidebar;
