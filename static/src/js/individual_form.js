/** @odoo-module **/

document.addEventListener("DOMContentLoaded", () => {
    const nextBtn   = document.getElementById("beneficiary_next");
    const backBtn   = document.getElementById("beneficiary_back");
    const submitBtn = document.getElementById("beneficiary_submit");  // only used if exists
    const page1     = document.getElementById("page1");
    const page2     = document.getElementById("page2");

    if (!page1 || !page2) {
        console.warn("Multi-step page elements missing – wizard not initialized");
        return;
    }

    // ── NEXT ──
    if (nextBtn) {
        nextBtn.addEventListener("click", () => {
            const requiredFields = page1.querySelectorAll("[required], [required='required'], [required='1']");
            let isValid = true;
            let firstInvalid = null;

            requiredFields.forEach((field) => {
                // Skip if field is hidden (important for multi-step)
                if (field.offsetParent === null) return;

                if (!field.value.trim()) {
                    isValid = false;
                    field.classList.add("is-invalid");
                    if (!firstInvalid) firstInvalid = field;
                } else {
                    field.classList.remove("is-invalid");
                }
            });

            if (!isValid) {
                if (firstInvalid) {
                    firstInvalid.focus();
                    firstInvalid.reportValidity();
                }
                return;
            }

            // Switch pages
            page1.style.display = "none";
            page2.style.display = "block";
            if (backBtn) backBtn.style.display = "inline-block";
            nextBtn.style.display = "none";
        });
    }

    // ── BACK ──
    if (backBtn) {
        backBtn.addEventListener("click", () => {
            page2.style.display = "none";
            page1.style.display = "block";
            backBtn.style.display = "none";
            if (nextBtn) nextBtn.style.display = "inline-block";
        });
    }

    // ── SUBMIT protection (recommended) ──
    const form = document.querySelector("#create_individual_form, #update_individual_form");
    if (form) {
        form.addEventListener("submit", (e) => {
            // Optional: final client-side checks (beyond HTML5)
            // e.g. phone length, email format, etc.

            if (!form.checkValidity()) {
                e.preventDefault();
                form.reportValidity();
            }
            // If valid → form submits normally to controller
        });
    }
});

///** @odoo-module **/
//
//document.addEventListener("DOMContentLoaded", () => {
//    const nextBtn   = document.getElementById("beneficiary_next");
//    const backBtn   = document.getElementById("beneficiary_back");
//    const submitBtn = document.getElementById("beneficiary_submit");
//    const page1     = document.getElementById("page1");
//    const page2     = document.getElementById("page2");
//
//    if (!page1 || !page2) {
//        console.warn("Page elements missing – multi-step not initialized");
//        return;
//    }
//
//    // ── NEXT BUTTON ── validate page 1 only
//    if (nextBtn) {
//        nextBtn.addEventListener("click", () => {
//            let isValid = true;
//            const requiredFields = page1.querySelectorAll("[required]");
//
//            let firstInvalid = null;
//
//            requiredFields.forEach((field) => {
//                if (!field.value.trim() && field.offsetParent !== null) {
//                    isValid = false;
//                    field.classList.add("is-invalid");
//                    if (!firstInvalid) firstInvalid = field;
//                } else {
//                    field.classList.remove("is-invalid");
//                }
//            });
//
//            if (!isValid) {
//                if (firstInvalid) {
//                    firstInvalid.reportValidity();   // show tooltip on first error
//                    firstInvalid.focus();
//                }
//                console.log("Page 1 validation failed");
//                return;
//            }
//
//            // Success → switch pages
//            page1.style.display = "none";
//            page2.style.display = "block";
//            if (backBtn) backBtn.style.display = "inline-block";
//            if (nextBtn) nextBtn.style.display = "none";
//        });
//    }
//
//    // ── BACK BUTTON ──
//    if (backBtn) {
//        backBtn.addEventListener("click", () => {
//            page2.style.display = "none";
//            page1.style.display = "block";
//            backBtn.style.display = "none";
//            if (nextBtn) nextBtn.style.display = "inline-block";
//        });
//    }
//
//    // ── SUBMIT BUTTON ── full form validation before real submit
//    if (submitBtn) {
//        submitBtn.addEventListener("click", (e) => {
//            const form = submitBtn.closest("form");
//            if (!form) {
//                console.error("No form found for submit");
//                return;
//            }
//
//            let isValid = form.checkValidity();
//
//            if (!isValid) {
//                e.preventDefault();
//                form.reportValidity();   // shows browser messages for invalid fields
//                return;
//            }
//
//            // Optional: extra custom checks here (phone format, email, etc.)
//
//            // If everything ok → let browser submit (POST to action URL)
//            // No e.preventDefault() → form submits normally
//        });
//    }
//});
//


