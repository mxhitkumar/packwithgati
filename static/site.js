// Sends the quote form to Google Forms in the background.
// Without JS the form still posts straight to Google (only the date is lost).
document.querySelectorAll("form[data-gform]").forEach(function (form) {
	var date = form.querySelector("[type=date]");
	var status = form.querySelector(".form-status");
	var button = form.querySelector("button");
	date.min = new Date().toISOString().slice(0, 10);

	form.addEventListener("submit", function (event) {
		event.preventDefault();
		var data = new FormData(form);
		if (data.get("botcheck")) return; // honeypot: bots fill it, people never see it
		data.delete("botcheck");
		data.delete("date");
		var parts = date.value.split("-"); // Google Forms wants a date as three fields
		if (parts.length === 3) {
			data.set(date.dataset.entry + "_year", parts[0]);
			data.set(date.dataset.entry + "_month", parts[1]);
			data.set(date.dataset.entry + "_day", parts[2]);
		}
		button.disabled = true;
		status.textContent = "Sending…";
		// shortcut: no-cors hides Google's reply, so "sent" means the request left the browser, not that Google saved it. Upgrade to a server endpoint if leads go missing.
		fetch(form.action, { method: "POST", mode: "no-cors", body: data }).then(function () {
			form.reset();
			status.textContent = "Thank you. We will call you shortly.";
		}, function () {
			status.textContent = "Could not send. Please call " + form.dataset.phone + ".";
		}).then(function () {
			button.disabled = false;
		});
	});
});

// Calculators. All numbers come from the JSON that build.py prints into the page.
var ratesEl = document.getElementById("rates");
if (ratesEl) {
	var R = JSON.parse(ratesEl.textContent);
	var whole = function (input, max) { return Math.min(Math.max(parseInt(input.value, 10) || 0, 0), max); };
	var inr = function (n) { return "₹" + (Math.round(n / 100) * 100).toLocaleString("en-IN"); };
	var quoteLink = ' <a href="' + (document.getElementById("quote") ? "#quote" : "/#quote") + '">Get an exact written quote</a>';

	var cost = document.getElementById("cost-calc");
	var runCost = function () {
		var f = cost.elements, home = R.homes[f.size.value], base = home.cost[f.route.value];
		var k = (1 + R.floorStep * whole(f.floors, 20)) * f.pack.value;
		cost.querySelector("output").innerHTML = "<strong>" + inr(base[0] * k) + " – " + inr(base[1] * k) + "</strong>" +
			"Typical vehicle: " + home.truck + " · Crew: " + home.crew + " · Cartons: " + home.cartons + "." + quoteLink;
	};
	cost.addEventListener("input", runCost);
	runCost();

	var load = document.getElementById("load-calc");
	if (load) {
		var runLoad = function () {
			var cft = 0;
			load.querySelectorAll("[data-cft]").forEach(function (i) { cft += whole(i, 99) * i.dataset.cft; });
			var truck = R.trucks.filter(function (t) { return t[1] >= cft * 1.1; })[0]; // 10% spare: goods never stack perfectly
			load.querySelector("output").innerHTML = "<strong>About " + cft + " cu ft</strong>" +
				(cft ? "Suggested vehicle: " + (truck ? truck[0] : "a 20 ft or larger container, or two vehicles") + "." : "Add your items above.") + quoteLink;
		};
		load.addEventListener("input", runLoad);
		runLoad();
	}
}

// Mobile menu button.
var menuBtn = document.querySelector(".menu-btn");
menuBtn.addEventListener("click", function () {
	menuBtn.setAttribute("aria-expanded", menuBtn.getAttribute("aria-expanded") !== "true");
});

// Home hero bar: carries "moving from" into the quote form and moves on to the next field.
var bar = document.querySelector("form[data-prefill]");
if (bar) bar.addEventListener("submit", function (event) {
	event.preventDefault();
	var quote = document.getElementById("quote"), from = quote.elements["entry.412959369"];
	from.value = bar.querySelector("input").value.trim();
	quote.scrollIntoView();
	(from.value ? quote.elements["entry.908649083"] : from).focus({ preventScroll: true });
});

// Packing guides: filter pills. The hub also opens pre-filtered from a link such as /packing-guides.html#safety.
var filters = document.querySelectorAll("[data-filter]");
var applyFilter = function (cat) {
	filters.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.filter === cat); });
	document.querySelectorAll("[data-cat]").forEach(function (c) { c.hidden = cat !== "" && c.dataset.cat !== cat; });
};
filters.forEach(function (b) {
	b.addEventListener("click", function () { applyFilter(b.dataset.filter); });
	if (b.dataset.filter && b.dataset.filter === location.hash.slice(1)) applyFilter(b.dataset.filter);
});
