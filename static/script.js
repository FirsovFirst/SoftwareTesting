(function () {
    const form = document.getElementById('calcForm');
    const num1 = document.getElementById('num1');
    const num2 = document.getElementById('num2');
    const operation = document.getElementById('operation');
    const display = document.getElementById('display');
    const errorEl = document.getElementById('error');
    const btnClear = document.getElementById('btnClear');

    function setResult(value, isError) {
        if (isError) {
            display.textContent = '—';
            display.classList.add('empty');
            errorEl.textContent = value;
            errorEl.style.display = 'block';
        } else {
            display.textContent = value;
            display.classList.remove('empty');
            errorEl.textContent = '';
            errorEl.style.display = 'none';
        }
    }

    function clearAll() {
        num1.value = '';
        num2.value = '';
        operation.selectedIndex = 0;
        display.textContent = '—';
        display.classList.add('empty');
        errorEl.textContent = '';
        errorEl.style.display = 'none';
        num1.focus();
    }

    form.addEventListener('submit', function (e) {
        e.preventDefault();
        errorEl.textContent = '';
        errorEl.style.display = 'none';

        fetch('/calculate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                a: num1.value.trim(),
                b: num2.value.trim(),
                operation: operation.value
            })
        })
            .then(function (res) { return res.json(); })
            .then(function (data) {
                if (data.error) {
                    setResult(data.error, true);
                } else {
                    setResult(String(data.result), false);
                }
            })
            .catch(function () {
                setResult('Ошибка соединения с сервером', true);
            });
    });

    btnClear.addEventListener('click', clearAll);
})();
