let chart;

async function updateDashboard() {
    const filter = document.getElementById("filter").value;
    const res = await fetch(`/get_data?filter=${filter}`);
    const data = await res.json();

    document.getElementById("orders").innerText = data.total_orders;
    document.getElementById("revenue").innerText = data.total_revenue;
    document.getElementById("highest").innerText = `${data.highest_pizza.name} (${data.highest_pizza.size}) - ₹${data.highest_pizza.price}`;
    document.getElementById("common").innerText = `${data.common_size.size} (${data.common_size.order_count} orders)`;

    const ctx = document.getElementById('topPizzasChart').getContext('2d');
    if(chart) chart.destroy();
    chart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: data.top_pizzas.map(p => p.name),
            datasets: [{
                label: 'Quantity Ordered',
                data: data.top_pizzas.map(p => p.total_ordered),
                backgroundColor: 'rgba(255, 99, 132, 0.6)'
            }]
        },
        options: { responsive:true, scales: { y: { beginAtZero:true } } }
    });
}

// Initial load
updateDashboard();
