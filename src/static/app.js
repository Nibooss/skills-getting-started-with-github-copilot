document.addEventListener("DOMContentLoaded", () => {
  const activitiesList = document.getElementById("activities-list");
  const activitySelect = document.getElementById("activity");
  const signupForm = document.getElementById("signup-form");
  const messageDiv = document.getElementById("message");
  const emailInput = document.getElementById("email");
  const signupButton = document.getElementById("signup-button");
  const unregisterButton = document.getElementById("unregister-button");

  // Email must contain an "@" and at least 3 letters before and after it,
  // followed by a top-level domain (e.g. "abc@def.edu")
  const emailPattern = /^[A-Za-z0-9._%+-]{3,}@[A-Za-z0-9.-]{3,}\.[A-Za-z]{2,}$/;

  // Explain why the current email entry is invalid (or "" if it is valid)
  function getEmailError(value) {
    const email = value.trim();
    if (email === "") {
      return "Please enter your email address.";
    }
    if (!email.includes("@")) {
      return "The email address must contain an \"@\" symbol.";
    }
    const [localPart, domain] = email.split("@");
    if (domain === undefined || email.split("@").length > 2) {
      return "The email address must contain exactly one \"@\" symbol.";
    }
    if (localPart.length < 3) {
      return "The part before the \"@\" must contain at least 3 characters.";
    }
    if (!domain.includes(".")) {
      return "The email address must contain a top-level domain (e.g. \".edu\" or \".com\").";
    }
    const domainParts = domain.split(".");
    if (domainParts[0].length < 3) {
      return "The domain name must contain at least 3 characters.";
    }
    const tld = domainParts[domainParts.length - 1];
    if (!/^[A-Za-z]{2,}$/.test(tld)) {
      return "The top-level domain must contain at least 2 letters (e.g. \".edu\" or \".com\").";
    }
    return "";
  }

  // Show the validation warning in gray while typing
  function showValidationWarning(error) {
    messageDiv.textContent = error;
    messageDiv.className = "warning";
    messageDiv.classList.remove("hidden");
  }

  // Enable the signup and unregister buttons only for a valid email-like entry
  emailInput.addEventListener("input", () => {
    const error = getEmailError(emailInput.value);
    signupButton.disabled = error !== "";
    unregisterButton.disabled = error !== "";

    if (error !== "") {
      showValidationWarning(error);
    } else {
      messageDiv.classList.add("hidden");
    }
  });

  // If the user tries to click a disabled button, turn the warning red
  function handleDisabledButtonClick() {
    const error = getEmailError(emailInput.value);
    if (error !== "") {
      showValidationWarning(error);
      messageDiv.className = "error";
    }
  }

  signupButton.addEventListener("click", handleDisabledButtonClick);
  unregisterButton.addEventListener("click", handleDisabledButtonClick);

  // Function to fetch activities from API
  async function fetchActivities() {
    try {
      const response = await fetch("/activities");
      const activities = await response.json();

      // Clear loading message
      activitiesList.innerHTML = "";
      activitySelect.innerHTML = '<option value="">-- Select an activity --</option>';

      // Populate activities list
      Object.entries(activities).forEach(([name, details]) => {
        const activityCard = document.createElement("div");
        activityCard.className = "activity-card";

        const spotsLeft = details.max_participants - details.participants.length;
        const participantsList = details.participants.length
          ? details.participants.map((participant) => `<li>👤 ${participant}</li>`).join("")
          : "<li>👤 No participants yet</li>";

        activityCard.innerHTML = `
          <h4>${name}</h4>
          <p>${details.description}</p>
          <p><strong>Schedule:</strong> ${details.schedule}</p>
          <p><strong>Availability:</strong> ${spotsLeft} spots left</p>
          <details class="participants">
            <summary>Participants <span class="participant-count">${details.participants.length}</span></summary>
            <ul class="participants-list">
              ${participantsList}
            </ul>
          </details>
        `;

        activitiesList.appendChild(activityCard);

        // Add option to select dropdown
        const option = document.createElement("option");
        option.value = name;
        option.textContent = name;
        activitySelect.appendChild(option);
      });
    } catch (error) {
      activitiesList.innerHTML = "<p>Failed to load activities. Please try again later.</p>";
      console.error("Error fetching activities:", error);
    }
  }

  // Handle form submission
  signupForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const email = document.getElementById("email").value;
    const activity = document.getElementById("activity").value;

    try {
      const response = await fetch(
        `/activities/${encodeURIComponent(activity)}/signup?email=${encodeURIComponent(email)}`,
        {
          method: "POST",
        }
      );

      const result = await response.json();

      if (response.ok) {
        messageDiv.textContent = result.message;
        messageDiv.className = "success";
        signupForm.reset();
        await fetchActivities();
      } else {
        messageDiv.textContent = result.detail || "An error occurred";
        messageDiv.className = "error";
      }

      messageDiv.classList.remove("hidden");

      // Hide message after 5 seconds
      setTimeout(() => {
        messageDiv.classList.add("hidden");
      }, 5000);
    } catch (error) {
      messageDiv.textContent = "Failed to sign up. Please try again.";
      messageDiv.className = "error";
      messageDiv.classList.remove("hidden");
      console.error("Error signing up:", error);
    }
  });

  // Handle unregister button click
  unregisterButton.addEventListener("click", async () => {
    const email = emailInput.value.trim();
    const activity = document.getElementById("activity").value;

    if (!email) {
      return;
    }

    try {
      const response = await fetch(
        `/activities/${encodeURIComponent(activity)}/unregister?email=${encodeURIComponent(email)}`,
        {
          method: "POST",
        }
      );

      const result = await response.json();

      if (response.ok) {
        messageDiv.textContent = result.message;
        messageDiv.className = "success";
        await fetchActivities();
      } else {
        messageDiv.textContent = result.detail || "An error occurred";
        messageDiv.className = "error";
      }

      messageDiv.classList.remove("hidden");

      // Hide message after 5 seconds
      setTimeout(() => {
        messageDiv.classList.add("hidden");
      }, 5000);
    } catch (error) {
      messageDiv.textContent = "Failed to unregister. Please try again.";
      messageDiv.className = "error";
      messageDiv.classList.remove("hidden");
      console.error("Error unregistering:", error);
    }
  });

  // Initialize app
  fetchActivities();
});
