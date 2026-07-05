const statusSelect = document.getElementById("admission_status");
const profileStatus = document.getElementById("profile-status");

statusSelect.addEventListener("change", function () {

    const studentId = statusSelect.dataset.studentId;
    const admissionStatus = statusSelect.value;

    fetch("/update-status", {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        body: new URLSearchParams({
            student_id: studentId,
            admission_status: admissionStatus
        })
    })
    .then(response => response.json())
    .then(data => {

    // Tell the Students page that data has changed
    localStorage.setItem("students_updated", "true");

    // Update the badge immediately
    profileStatus.classList.remove("admitted", "pending", "rejected");

    if (admissionStatus === "Admitted") {

        profileStatus.textContent = "Admitted";
        profileStatus.classList.add("admitted");

    }
    else if (admissionStatus === "Not Admitted") {

        profileStatus.textContent = "Not Admitted";
        profileStatus.classList.add("rejected");

    }
    else {

        profileStatus.textContent = "Undecided";
        profileStatus.classList.add("pending");

    }

    alert(data.message);

    })
    .catch(error => {

        console.error(error);
        alert("Something went wrong.");

    });

});