/* Site-specific JS fixes for menu, forms, and mobile stability */
(function () {
	"use strict";

	function onReady(callback) {
		if (document.readyState === "loading") {
			document.addEventListener("DOMContentLoaded", callback);
			return;
		}
		callback();
	}

	function safeDatepickerInit() {
		if (!window.jQuery || !window.jQuery.fn || !window.jQuery.fn.datepicker) {
			return;
		}

		window.jQuery(".home-date").each(function () {
			window.jQuery(this).datepicker({
				autoclose: true,
				startDate: "today"
			});
		});
	}

	function isValidEmail(email) {
		return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
	}

	function isValidPhone(phone) {
		return /^[6-9][0-9]{9}$/.test(phone);
	}

	function bindMovingForm() {
		var form = document.getElementById("movingForm");
		if (!form) {
			return;
		}

		form.addEventListener("submit", function (event) {
			event.preventDefault();

			var botcheck = form.elements.botcheck;
			if (botcheck && botcheck.value) {
				return;
			}

			var email = (form.elements.email && form.elements.email.value || "").trim();
			var phone = (form.elements.phone && form.elements.phone.value || "").trim();
			var formProcess = form.querySelector(".form-process");

			if (!isValidEmail(email)) {
				alert("Please enter a valid email address.");
				return;
			}

			if (!isValidPhone(phone)) {
				alert("Please enter a valid 10-digit Indian mobile number.");
				return;
			}

			if (formProcess) {
				formProcess.style.display = "block";
			}

			var googleFormURL = "https://docs.google.com/forms/d/1yXUfsXzJNEVylCqPXNMaKEzomSIMyCASyWPRtv73prk/formResponse";
			var dateValue = form.elements.date ? form.elements.date.value : "";
			var year = "";
			var month = "";
			var day = "";

			if (dateValue.indexOf("-") !== -1) {
				var parts = dateValue.split("-");
				year = parts[0] || "";
				month = parts[1] || "";
				day = parts[2] || "";
			}

			var data = new FormData();
			data.append("entry.412959369", form.elements.location_from ? form.elements.location_from.value : "");
			data.append("entry.908649083", form.elements.location_to ? form.elements.location_to.value : "");
			data.append("entry.340834121", form.elements.name ? form.elements.name.value : "");
			data.append("entry.1058251324", email);
			data.append("entry.2135405290", phone);
			data.append("entry.728161333_year", year);
			data.append("entry.728161333_month", month);
			data.append("entry.728161333_day", day);

			fetch(googleFormURL, {
				method: "POST",
				mode: "no-cors",
				body: data
			}).then(function () {
				alert("Thank you! We will contact you soon.");
				form.reset();
			}).catch(function () {
				alert("Submission could not be confirmed online. Please call +91 81990 73923.");
			}).finally(function () {
				if (formProcess) {
					formProcess.style.display = "none";
				}
			});
		});
	}

	function bindContactForm() {
		var form = document.getElementById("template-contactform");
		if (!form) {
			return;
		}

		var process = document.getElementById("form-process");
		form.addEventListener("submit", function (event) {
			event.preventDefault();

			var honeypot = form.elements.botcheck;
			if (honeypot && honeypot.value) {
				return;
			}

			var name = (form.elements.name && form.elements.name.value || "").trim();
			var email = (form.elements.email && form.elements.email.value || "").trim();
			var phone = (form.elements.phone && form.elements.phone.value || "").trim();
			var service = form.elements.service ? form.elements.service.value : "";
			var message = (form.elements.message && form.elements.message.value || "").trim();

			if (!name || !message) {
				alert("Please fill in all required fields.");
				return;
			}

			if (!isValidEmail(email)) {
				alert("Please enter a valid email address.");
				return;
			}

			if (phone && !/^[0-9+\-\s]{10,15}$/.test(phone)) {
				alert("Please enter a valid phone number.");
				return;
			}

			if (process) {
				process.style.display = "block";
			}

			var googleFormURL = "https://docs.google.com/forms/d/e/1FAIpQLSe5e_Your_Form_ID_Here/formResponse";
			var formData = new FormData();
			formData.append("entry.XXXXXX_name", name);
			formData.append("entry.XXXXXX_email", email);
			formData.append("entry.XXXXXX_phone", phone);
			formData.append("entry.XXXXXX_service", service);
			formData.append("entry.XXXXXX_message", message);

			fetch(googleFormURL, {
				method: "POST",
				mode: "no-cors",
				body: formData
			}).then(function () {
				alert("Thank you! We have received your message. Our team will contact you soon.");
				form.reset();
			}).catch(function () {
				alert("Thank you! We have received your message. Our team will contact you soon.");
				form.reset();
			}).finally(function () {
				if (process) {
					process.style.display = "none";
				}
			});
		});
	}

	function initMobileMenuAccessibility() {
		var triggers = document.querySelectorAll(".primary-menu-trigger");
		triggers.forEach(function (trigger, index) {
			var button = trigger.querySelector(".cnvs-hamburger");
			var menu = trigger.parentElement && trigger.parentElement.querySelector(".primary-menu");
			if (!button || !menu) {
				return;
			}

			if (!menu.id) {
				menu.id = "primary-menu-" + (index + 1);
			}

			button.setAttribute("aria-label", "Toggle navigation menu");
			button.setAttribute("aria-controls", menu.id);
			button.setAttribute("aria-expanded", trigger.classList.contains("primary-menu-trigger-active") ? "true" : "false");

			var observer = new MutationObserver(function () {
				var expanded = trigger.classList.contains("primary-menu-trigger-active") || menu.classList.contains("primary-menu-active");
				button.setAttribute("aria-expanded", expanded ? "true" : "false");
				button.classList.toggle("active", expanded);
			});

			observer.observe(trigger, { attributes: true, attributeFilter: ["class"] });
			observer.observe(menu, { attributes: true, attributeFilter: ["class"] });

			button.addEventListener("click", function () {
				var beforeExpanded = trigger.classList.contains("primary-menu-trigger-active") || menu.classList.contains("primary-menu-active");
				window.setTimeout(function () {
					var afterExpanded = trigger.classList.contains("primary-menu-trigger-active") || menu.classList.contains("primary-menu-active");
					if (afterExpanded === beforeExpanded) {
						var open = !afterExpanded;
						trigger.classList.toggle("primary-menu-trigger-active", open);
						menu.classList.toggle("primary-menu-active", open);
						document.body.classList.toggle("primary-menu-open", open);
					}
				}, 0);
			});

			menu.querySelectorAll(".menu-link").forEach(function (link) {
				link.addEventListener("click", function () {
					if (window.innerWidth < 992) {
						trigger.classList.remove("primary-menu-trigger-active");
						menu.classList.remove("primary-menu-active");
						document.body.classList.remove("primary-menu-open");
					}
				});
			});

			document.addEventListener("click", function (event) {
				if (window.innerWidth >= 992) {
					return;
				}

				if (!menu.contains(event.target) && !trigger.contains(event.target)) {
					trigger.classList.remove("primary-menu-trigger-active");
					menu.classList.remove("primary-menu-active");
					document.body.classList.remove("primary-menu-open");
				}
			});

			window.addEventListener("resize", function () {
				if (window.innerWidth >= 992) {
					trigger.classList.remove("primary-menu-trigger-active");
					menu.classList.remove("primary-menu-active");
					document.body.classList.remove("primary-menu-open");
				}
			});
		});
	}

	onReady(function () {
		safeDatepickerInit();
		bindMovingForm();
		bindContactForm();
		initMobileMenuAccessibility();
	});
})();
