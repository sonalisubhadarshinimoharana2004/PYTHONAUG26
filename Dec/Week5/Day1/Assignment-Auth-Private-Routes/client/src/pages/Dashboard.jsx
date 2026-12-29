function Dashboard() {
  return (
    <div>
      <h1>Admin Dashboard</h1>
      <p>Welcome to Admin Dashboard!</p>

      <div className="stats">
        <div>
          <h3>Total Users</h3>
          <h2>120</h2>
        </div>

        <div>
          <h3>Total Posts</h3>
          <h2>45</h2>
        </div>

        <div>
          <h3>Total Categories</h3>
          <h2>12</h2>
        </div>
      </div>

      <h2>User Profile</h2>
      <p>Name: Admin User</p>
      <p>Email: admin@gmail.com</p>
      <p>Role: Administrator</p>
    </div>
  );
}

export default Dashboard;
