import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";

function Profile() {
  const navigate = useNavigate();

  const [profile, setProfile] = useState(null);
  const [error, setError] = useState("");

  const token = localStorage.getItem("token");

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

        setProfile(res.data);

      } catch (err) {
        if (err.response?.status === 401) {
          localStorage.removeItem("token");
          navigate("/login");
        } else {
          setError("Unable to load profile");
        }
      }
    };

    fetchProfile();
  }, [token, navigate]);

  const handleLogout = async () => {
    try {
      await axios.post(
        "http://127.0.0.1:8000/api/logout/",
        {},
        {
          headers: {
            Authorization: `Token ${token}`
          }
        }
      );

      localStorage.removeItem("token");
      navigate("/login");

    } catch {
      setError("Logout failed. Please try again.");
    }
  };

  const fields = [
    ["Username", "username"],
    ["Email", "email"],
    ["Gender", "gender"],
    ["Phone Number", "phone"],
    ["Address", "address"],
    ["City", "city"],
    ["District", "district"],
    ["State", "state"],
    ["Country", "country"]
  ];

  return (
    <div className="container">
      <h2>User Profile</h2>

      <p className="error">{error}</p>

      {profile && (
        <>
          {fields.map(([label, key]) => (
            <div className="profile-row" key={key}>
              <strong>{label}:</strong>
              <span>{profile[key] || "Not Updated"}</span>
            </div>
          ))}

          <button onClick={() => navigate("/edit-profile")}>
            Edit Profile
          </button>

          <button className="logout" onClick={handleLogout}>
            Logout
          </button>
        </>
      )}
    </div>
  );
}

export default Profile;