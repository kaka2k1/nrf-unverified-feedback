# Kiểm tra Monte Carlo cho lý thuyết NRF v2

Mỗi cấu hình dùng 100,000 lần lặp độc lập, seed 20261125. Sai số chuẩn (SE) được tính trên mất mát mỗi lần lặp hoặc trên các cặp độc lập khi ước lượng phương sai hiệu chuẩn. Cận Hoeffding và giới hạn tiệm cận có cột đối chiếu riêng trong dữ liệu JSON.

| Nhóm | Cấu hình | Đối chiếu chính xác | Sai lệch tuyệt đối lớn nhất | Sai lệch lớn nhất (SE) |
|---|---:|---:|---:|---:|
| MSE K lớp | 13 | 26 | 7.05204e-05 | 2.290 |
| Accuracy nhị phân | 22 | 44 | 0.00205391 | 1.827 |
| Accuracy K lớp | 3 | 4 | 0.000123532 | 0.225 |
| Hiệu chuẩn nhiều nguồn | 10 | 41 | 0.0241182 | 3.230 |
| Gộp ngữ cảnh | 1 | 1 | 3.2032e-05 | 0.491 |

Sai lệch tuyệt đối sử dụng đơn vị của đại lượng tương ứng. Nhóm nhiều nguồn gồm các đại lượng đã nhân với $m$ hoặc $n$.

## MSE theo số lớp

| K | Nhiễu | Tỷ giá bình phương tối thiểu | Tỷ giá tối ưu trong lớp ước lượng tuyến tính vô hướng |
|---:|---:|---:|---:|
| 2 | 0.19274 | 1.1823 | 1.5269 |
| 2 | 0.23274 | 1.0000 | 1.3636 |
| 2 | 0.27274 | 0.8793 | 1.2445 |
| 3 | 0.27032 | 1.1300 | 1.4810 |
| 3 | 0.31032 | 1.0000 | 1.3636 |
| 3 | 0.35032 | 0.9044 | 1.2709 |
| 8 | 0.36729 | 1.0956 | 1.4504 |
| 8 | 0.40729 | 1.0000 | 1.3636 |
| 8 | 0.44729 | 0.9244 | 1.2911 |
| 3 | 0.66667 | 1.0000 | 1.0000 |
| 3 | 0.95000 | 1.2819 | 1.3971 |
| 5 | 0.40000 | 2.0000 | 2.0000 |
| 3 | 0.00000 | 5.0000 | 5.0000 |

## Accuracy

- Phản ví dụ hữu hạn, $n=3$. Tỷ giá đúng tăng từ 0.990 ở $m=1$ lên 1.000 ở $m=3$.
- Điều kiện gần sạch, $n=9$. Tỷ giá đúng giảm nghiêm ngặt ở cả chín mức ngân sách.
- Đối chiếu giới hạn cục bộ dùng xác suất sai đúng từ tổng nhị thức.

| n | Sai lệch xác suất sai so với giới hạn, lớn nhất | Sai lệch tỷ giá so với giới hạn, lớn nhất |
|---:|---:|---:|
| 41 | 0.003419 | 0.162023 |
| 401 | 0.000347 | 0.016681 |
| 4001 | 0.000035 | 0.001667 |

Cận Hoeffding trừ công thức đúng (xác suất chọn sai hoặc regret), min–max trên 48 đối chiếu là 0.006829–0.796579.

Cận Hoeffding trừ Monte Carlo (xác suất chọn sai hoặc regret), min–max trên 2 đối chiếu là 0.348554–0.863161.

## Hiệu chuẩn nhiều nguồn và ngữ cảnh

| Cấu hình | m | ρ | Tỷ giá biết độ tin cậy | Tỷ giá plug-in đúng | Tỷ giá giới hạn | mM đúng / giới hạn |
|---|---:|---:|---:|---:|---:|---:|
| context A, plug-in | 10 | 0.25000 | 1.1493 | 0.9796 | 0.9369 | 0.403216 / 0.421591 |
| context B, Beta | 20 | 0.25000 | 2.0934 | 1.7446 | 2.0033 | 0.356302 / 0.310285 |
| three sources, Beta | 20 | 0.25000 | 1.4888 | 1.2227 | 1.1455 | 0.323052 / 0.344836 |
| sparse high signal, Beta | 100 | 0.09091 | 1.5766 | 0.7579 | 0.2951 | 0.521207 / 1.338376 |
| fixed rho, low signal, plug-in | 100 | 0.33333 | 1.6351 | 1.6047 | 1.5969 | 0.387369 / 0.389256 |
| sparse high signal, Beta | 1000 | 0.00990 | 7.5183 | 0.3406 | 0.2951 | 1.159790 / 1.338376 |
| fixed rho, low signal, plug-in | 1000 | 0.33333 | 1.6351 | 1.5977 | 1.5969 | 0.389066 / 0.389256 |
| sparse high signal, Beta | 3000 | 0.00332 | 20.8152 | 0.3095 | 0.2951 | 1.276155 / 1.338376 |
| fixed rho, low signal, plug-in | 3000 | 0.33333 | 1.6351 | 1.5972 | 1.5969 | 0.389192 / 0.389256 |
| sparse uniform, Beta | 3000 | 0.00332 | 32.9125 | 32.7915 | ∞ | 0.020331 / 0.000000 |

Ở cấu hình phân phối đều, $nM$ đúng là 6.119481, Monte Carlo 6.095363, giới hạn 6.267137.
Tỷ giá gộp hai ngữ cảnh là 1.2845.

Dữ liệu đầy đủ, SE, độ lỏng của cận và tài nguyên có trong [check.json](check.json).
