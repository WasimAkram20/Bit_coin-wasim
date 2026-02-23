document.addEventListener('DOMContentLoaded', () => {
    fetchData();
    fetchPrediction();
});

async function fetchData() {
    try {
        const response = await fetch('/api/data');
        const data = await response.json();
        
        if (data.error) {
            console.error(data.error);
            return;
        }

        renderPriceChart(data.dates, data.prices);
    } catch (error) {
        console.error('Error fetching data:', error);
    }
}

async function fetchPrediction() {
    try {
        const response = await fetch('/api/predict?window=30');
        const data = await response.json();
        
        displayPrediction(data);
        renderGAF(data.gaf);
    } catch (error) {
        console.error('Error fetching prediction:', error);
    }
}

function renderPriceChart(dates, prices) {
    const trace = {
        x: dates,
        y: prices,
        type: 'scatter',
        mode: 'lines',
        line: {
            color: '#38bdf8',
            width: 2
        },
        fill: 'tozeroy',
        fillcolor: 'rgba(56, 189, 248, 0.1)'
    };

    const layout = {
        paper_bgcolor: 'rgba(0,0,0,0)',
        plot_bgcolor: 'rgba(0,0,0,0)',
        font: {
            color: '#94a3b8'
        },
        margin: { t: 10, r: 10, b: 40, l: 60 },
        xaxis: {
            gridcolor: '#334155',
            showgrid: false
        },
        yaxis: {
            gridcolor: '#334155'
        }
    };

    Plotly.newPlot('price-chart', [trace], layout, {responsive: true, displayModeBar: false});
}

function displayPrediction(data) {
    const container = document.getElementById('prediction-display');
    const trendClass = data.trend === 'UP' ? 'UP' : 'DOWN';
    const arrow = data.trend === 'UP' ? '▲' : '▼';
    
    container.innerHTML = `
        <div class="prediction-value ${trendClass}">
            ${arrow} ${data.trend}
        </div>
        <div class="confidence">
            Confidence: ${(data.confidence * 100).toFixed(1)}%
        </div>
    `;
}

function renderGAF(gafMatrix) {
    // gafMatrix is a 2D array of values between -1 and 1
    
    const data = [{
        z: gafMatrix,
        type: 'heatmap',
        colorscale: 'Viridis'
    }];

    const layout = {
        paper_bgcolor: 'rgba(0,0,0,0)',
        plot_bgcolor: 'rgba(0,0,0,0)',
        font: {
            color: '#94a3b8'
        },
        margin: { t: 0, r: 0, b: 0, l: 0 },
        xaxis: { visible: false },
        yaxis: { visible: false, scaleanchor: 'x' } // Keep aspect ratio square
    };

    Plotly.newPlot('gaf-heatmap', [data], layout, {responsive: true, displayModeBar: false});
}
