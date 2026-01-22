function checkPasswordStrength() {
    const password = document.getElementById("password").value;

    let strength= 0;
    let remarks= "";
    let color ="";

    let lower_count = 0;
    let upper_count= 0;
    let num_count=0;
    let ws_count= 0;
    let sc_count= 0;

    for (let char of password) {
        if (char >='a' && char<='z') {
            lower_count++;
        } else if (char >='A' && char<= 'Z') {
            upper_count++;
        } else if (char >= '0' && char<= '9') {
            num_count++;
        } else if (char=== " ") {
            ws_count++;
        } else {
            sc_count++;
        }
    }

    if (lower_count>= 1) strength++;
    if (upper_count >= 1) strength++;
    if (num_count>= 1) strength++;
    if (ws_count>= 1) strength++;
    if (sc_count>= 1) strength++;

    if (strength === 1) {
        remarks = "Password is too weak";
        color="red";
    } else if (strength > 1 && strength <= 4) {
        remarks = "Not too Strong, can be stronger";
        color="orange";
    } else if (strength === 5) {
        remarks = "Strong enough!";
        color= "green";
    } else {
        remarks = "Super Strong password, good job!!!";
        color= "green";
    }

    const result = document.getElementById("result");
    result.innerHTML = `Your password strength is ${strength}.<br>${remarks}`;
    result.style.color = color;
}