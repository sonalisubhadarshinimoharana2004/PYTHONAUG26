import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";

function EditProfile() {
  const navigate = useNavigate();

  const token = localStorage.getItem("token");

  const [form, setForm] = useState({
    gender: "",
    phone: "",
    address: "",
    city: "",
    district: "",
    state: "",
    country: ""
  });

  const [message, setMessage] = useState("");
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    if (!token) {
      navigate("/login");
      return;
    }

    const fetchProfile = async () => {
      try {
        const res = await axios.get(
          "http://127.0.0.1:8000/api/profile/",
          {
            headers: {
              Authorization: `Token ${token}`
            }
          }
        );

        setForm(res.data);
        setLoaded(true);

      } catch {
        setMessage("Unable to load profile");
      }
    };

    fetchProfile();
  }, [token, navigate]);

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      await axios.put(
        "http://127.0.0.1:8000/api/profile/",
        form,
        {
          headers: {
            Authorization: `Token ${token}`
          }
        }
      );

      setMessage("Profile updated successfully");

      setTimeout(() => {
        navigate("/profile");
      }, 1000);

    } catch (err) {
      setMessage(
        JSON.stringify(err.response?.data) ||
        "Update failed"
      );
    }
  };

  return (
    <div className="container">
      <h2>Edit Profile</h2>

      {loaded && (
        <form onSubmit={handleSubmit}>

          <label>Gender</label>

          <select
            name="gender"
            value={form.gender}
            onChange={handleChange}
          >
            <option value="">Select Gender</option>
            <option value="Male">Male</option>
            <option value="Female">Female</option>
            <option value="Other">Other</option>
          </select>

          <input
            name="phone"
            placeholder="Phone Number"
            value={form.phone}
            onChange={handleChange}
          />

          <textarea
            name="address"
            placeholder="Address"
            value={form.address}
            onChange={handleChange}
          />

          <input
            name="city"
            placeholder="City"
            value={form.city}
            onChange={handleChange}
          />

          <input
            name="district"
            placeholder="District"
            value={form.district}
            onChange={handleChange}
          />

          <input
            name="state"
            placeholder="State"
            value={form.state}
            onChange={handleChange}
          />

          <input
            name="country"
            placeholder="Country"
            value={form.country}
            onChange={handleChange}
          />

          <button type="submit">Update Profile</button>

        </form>
      )}

      <p>{message}</p>

      <button onClick={() => navigate("/profile")}>
        Back to Profile
      </button>
    </div>
  );
}

export default EditProfile;