# Reflection — Lab 19

**Tên:** Mã Khoa Học
**Cohort:** A20-K1
**Path đã chạy:** lite 

---

## Câu hỏi (≤ 200 chữ)

> Trên golden set 50 queries, mode nào thắng ở loại query nào (`exact` /
> `paraphrase` / `mixed`), và tại sao? Khi nào bạn **không** dùng hybrid
> (i.e. khi nào pure BM25 hoặc pure vector là lựa chọn đúng)?

Với **exact**, BM25 thường mạnh vì trùng từ kỹ thuật trực tiếp nên điểm sparse cao. Với **paraphrase**, vector thường thắng vì truy vấn không mang literal nhưng vẫn gần nghĩa trong không gian embedding. Với **mixed**, hybrid (RRF) gom tín hiệu lexical và semantic nên bớt lệch so với chỉ một retriever. Khi **không** nên hybrid: hệ thống ràng **độ trễ / chi phí** (một index, một round-trip); bài toán yêu cầu **khớp từ chính xác** (BM25 đủ); hoặc ngược lại **semantic-only** (clustering, trùng nghĩa, ít từ khóa ổn định). Hybrid hợp khi chất lượng tail quan trọng hơn chi phí vận hành gấp đôi pipeline.

---

## Điều ngạc nhiên nhất khi làm lab này

_(Optional, 1–2 câu)_

RRF với `k = 60` ghép hai ranking khác nhau mà không cần huấn luyện thêm; đổi `k` hoặc độ sâu top-K ảnh hưởng rõ đến P99.

---

## Bonus challenge

- [ ] Chưa làm bonus (xem `bonus/`)
- [ ] Pair work với: _[tên nếu có]_
