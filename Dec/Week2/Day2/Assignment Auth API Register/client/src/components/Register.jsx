import { useState } from "react";
import "./Register.css";

function Register() {
  const [form, setForm] = useState({
    username: "",
    email: "",
    password: "",
  });

  const [errors, setErrors] = useState({});
  const [success, setSuccess] = useState("");

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setErrors({});
    setSuccess("");

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/api/register/",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(form),
        }
      );

      const data = await response.json();

      if (response.status === 201) {
        localStorage.setItem("token", data.token);
        setSuccess("Registration successful!");

        setForm({
          username: "",
          email: "",
          password: "",
        });
      } else if (response.status === 400) {
        setErrors(data);
      } else {
        setErrors({ detail: "Registration failed." });
      }
    } catch {
      setErrors({
        detail: "Cannot connect to Django server.",
      });
    }
  };

  return (
    <div className="register-page">
      <div className="register-left">
        <h2>Sprout</h2>
        <h1>Every big thing<br />starts small</h1>
        <p>Register and start growing.</p>
      </div>

      <div className="register-card">
        <h2>Create your account</h2>

        <form onSubmit={handleSubmit}>
          <label>Username</label>
          <input
            type="text"
            name="username"
            placeholder="Enter your username"
            value={form.username}
            onChange={handleChange}
            required
          />
          <small>{errors.username}</small>

          <label>Email address</label>
          <input
            type="email"
            name="email"
            placeholder="Enter your email"
            value={form.email}
            onChange={handleChange}
            required
          />
          <small>{errors.email}</small>

          <label>Password</label>
          <input
            type="password"
            name="password"
            placeholder="Enter your password"
            value={form.password}
            onChange={handleChange}
            required
          />
          <small>{errors.password}</small>

          <small>{errors.detail || errors.non_field_errors}</small>

          <button type="submit">Register</button>

          {success && <p className="success">{success}</p>}
        </form>
      </div>
    </div>
  );
}

export default Register;