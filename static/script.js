document.addEventListener('DOMContentLoaded', function() {
    const ctx = document.getElementById('temperatureChart').getContext('2d');
    const days = forecastData.map(item => item.day);
    const temps = forecastData.map(item => item.temp);

    new Chart(ctx, {
        type: 'line',
        data: {
            labels: days,
            datasets: [{
                label: 'Temperature (°C)',
                data: temps,
                borderColor: 'rgba(75, 192, 192, 1)',
                backgroundColor: 'rgba(75, 192, 192, 0.2)',
                borderWidth: 2,
                tension: 0.1
            }]
        },
        options: {
            scales: {
                y: {
                    beginAtZero: false
                    
                }
            }
        }
    });
});