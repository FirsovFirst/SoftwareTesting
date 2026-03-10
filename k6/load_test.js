import http from 'k6/http';
import { check, sleep } from 'k6';

// Базовый URL API (переопределяется через -e BASE_URL=...)
const BASE_URL = __ENV.BASE_URL || 'http://127.0.0.1:5000';

// Параметры нагрузки по умолчанию (переопределяются через -e)
const VUS = __ENV.VUS || 10;
const DURATION = __ENV.DURATION || '30s';

export const options = {
  vus: parseInt(VUS, 10),
  duration: DURATION,
  thresholds: {
    http_req_duration: ['p(95)<2000'], // 95% запросов быстрее 2 с
    http_req_failed: ['rate<0.1'],      // менее 10% ошибок
  },
};

export default function () {
  // GET на лёгкий endpoint
  const res = http.get(`${BASE_URL}/api/health`);
  check(res, { 'status is 200': (r) => r.status === 200 });
  check(res, { 'body has status': (r) => r.json('status') === 'ok' });

  // Опционально: второй GET для разнообразия нагрузки
  const res2 = http.get(`${BASE_URL}/api/items`);
  check(res2, { 'items status 200': (r) => r.status === 200 });

  sleep(0.5); // пауза между итерациями виртуального пользователя
}
