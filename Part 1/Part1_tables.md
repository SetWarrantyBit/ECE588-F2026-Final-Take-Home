# Part 1 Tables

Source: notebook outputs (`ECE588_FinalExam_Part1_{Cat,Car,Plane,Jellyfish}.ipynb`), repeat = 5000, Colab Tesla T4.

## Q3. Hardware Specifications

Test1–4 = the four test images. One table per model and data type; memory and temperature are read right after each 5000-image run, and power is that run's average (energy / time).

Idle (before any model was loaded): 15360 MB total, 450.19 MB used / 14909.81 MB free, 39 / 45 / 40 / 51 °C.

### Table 3.1: ResNet-18, float64

| GPU Specs | Test1 (Cat) | Test2 (Car) | Test3 (Plane) | Test4 (Jellyfish) |
| :--- | :---: | :---: | :---: | :---: |
| GPU Name | Tesla T4 | Tesla T4 | Tesla T4 | Tesla T4 |
| Memory (Total) | 15360 MB | 15360 MB | 15360 MB | 15360 MB |
| Memory (Used) | 772.19 MB | 772.19 MB | 772.19 MB | 772.19 MB |
| Memory (Free) | 14587.81 MB | 14587.81 MB | 14587.81 MB | 14587.81 MB |
| Temperature | 75 °C | 76 °C | 75 °C | 79 °C |
| Power (W) | 56.42 | 59.60 | 57.75 | 60.45 |

### Table 3.2: ResNet-18, float32

| GPU Specs | Test1 (Cat) | Test2 (Car) | Test3 (Plane) | Test4 (Jellyfish) |
| :--- | :---: | :---: | :---: | :---: |
| GPU Name | Tesla T4 | Tesla T4 | Tesla T4 | Tesla T4 |
| Memory (Total) | 15360 MB | 15360 MB | 15360 MB | 15360 MB |
| Memory (Used) | 862.19 MB | 862.19 MB | 862.19 MB | 862.19 MB |
| Memory (Free) | 14497.81 MB | 14497.81 MB | 14497.81 MB | 14497.81 MB |
| Temperature | 77 °C | 78 °C | 76 °C | 78 °C |
| Power (W) | 67.62 | 66.51 | 66.99 | 67.82 |

### Table 3.3: ResNet-18, float16

| GPU Specs | Test1 (Cat) | Test2 (Car) | Test3 (Plane) | Test4 (Jellyfish) |
| :--- | :---: | :---: | :---: | :---: |
| GPU Name | Tesla T4 | Tesla T4 | Tesla T4 | Tesla T4 |
| Memory (Total) | 15360 MB | 15360 MB | 15360 MB | 15360 MB |
| Memory (Used) | 800.19 MB | 800.19 MB | 800.19 MB | 800.19 MB |
| Memory (Free) | 14559.81 MB | 14559.81 MB | 14559.81 MB | 14559.81 MB |
| Temperature | 73 °C | 73 °C | 73 °C | 71 °C |
| Power (W) | 44.12 | 44.50 | 43.91 | 45.48 |

### Table 3.4: MobileNet-V2, float64

| GPU Specs | Test1 (Cat) | Test2 (Car) | Test3 (Plane) | Test4 (Jellyfish) |
| :--- | :---: | :---: | :---: | :---: |
| GPU Name | Tesla T4 | Tesla T4 | Tesla T4 | Tesla T4 |
| Memory (Total) | 15360 MB | 15360 MB | 15360 MB | 15360 MB |
| Memory (Used) | 998.19 MB | 998.19 MB | 998.19 MB | 998.19 MB |
| Memory (Free) | 14361.81 MB | 14361.81 MB | 14361.81 MB | 14361.81 MB |
| Temperature | 78 °C | 75 °C | 78 °C | 80 °C |
| Power (W) | 65.61 | 65.58 | 65.60 | 66.73 |

### Table 3.5: MobileNet-V2, float32

| GPU Specs | Test1 (Cat) | Test2 (Car) | Test3 (Plane) | Test4 (Jellyfish) |
| :--- | :---: | :---: | :---: | :---: |
| GPU Name | Tesla T4 | Tesla T4 | Tesla T4 | Tesla T4 |
| Memory (Total) | 15360 MB | 15360 MB | 15360 MB | 15360 MB |
| Memory (Used) | 990.19 MB | 990.19 MB | 990.19 MB | 990.19 MB |
| Memory (Free) | 14369.81 MB | 14369.81 MB | 14369.81 MB | 14369.81 MB |
| Temperature | 69 °C | 69 °C | 70 °C | 68 °C |
| Power (W) | 33.58 | 35.28 | 35.67 | 34.35 |

### Table 3.6: MobileNet-V2, float16

| GPU Specs | Test1 (Cat) | Test2 (Car) | Test3 (Plane) | Test4 (Jellyfish) |
| :--- | :---: | :---: | :---: | :---: |
| GPU Name | Tesla T4 | Tesla T4 | Tesla T4 | Tesla T4 |
| Memory (Total) | 15360 MB | 15360 MB | 15360 MB | 15360 MB |
| Memory (Used) | 922.19 MB | 922.19 MB | 922.19 MB | 922.19 MB |
| Memory (Free) | 14437.81 MB | 14437.81 MB | 14437.81 MB | 14437.81 MB |
| Temperature | 70 °C | 71 °C | 71 °C | 68 °C |
| Power (W) | 31.05 | 33.27 | 33.38 | 31.53 |

### Table 3.7: SqueezeNet 1.0, float64

| GPU Specs | Test1 (Cat) | Test2 (Car) | Test3 (Plane) | Test4 (Jellyfish) |
| :--- | :---: | :---: | :---: | :---: |
| GPU Name | Tesla T4 | Tesla T4 | Tesla T4 | Tesla T4 |
| Memory (Total) | 15360 MB | 15360 MB | 15360 MB | 15360 MB |
| Memory (Used) | 860.19 MB | 860.19 MB | 860.19 MB | 860.19 MB |
| Memory (Free) | 14499.81 MB | 14499.81 MB | 14499.81 MB | 14499.81 MB |
| Temperature | 75 °C | 74 °C | 76 °C | 76 °C |
| Power (W) | 66.84 | 67.88 | 67.81 | 68.59 |

### Table 3.8: SqueezeNet 1.0, float32

| GPU Specs | Test1 (Cat) | Test2 (Car) | Test3 (Plane) | Test4 (Jellyfish) |
| :--- | :---: | :---: | :---: | :---: |
| GPU Name | Tesla T4 | Tesla T4 | Tesla T4 | Tesla T4 |
| Memory (Total) | 15360 MB | 15360 MB | 15360 MB | 15360 MB |
| Memory (Used) | 786.19 MB | 786.19 MB | 786.19 MB | 786.19 MB |
| Memory (Free) | 14573.81 MB | 14573.81 MB | 14573.81 MB | 14573.81 MB |
| Temperature | 71 °C | 71 °C | 71 °C | 70 °C |
| Power (W) | 55.37 | 50.75 | 51.58 | 58.15 |

### Table 3.9: SqueezeNet 1.0, float16

| GPU Specs | Test1 (Cat) | Test2 (Car) | Test3 (Plane) | Test4 (Jellyfish) |
| :--- | :---: | :---: | :---: | :---: |
| GPU Name | Tesla T4 | Tesla T4 | Tesla T4 | Tesla T4 |
| Memory (Total) | 15360 MB | 15360 MB | 15360 MB | 15360 MB |
| Memory (Used) | 700.19 MB | 700.19 MB | 700.19 MB | 700.19 MB |
| Memory (Free) | 14659.81 MB | 14659.81 MB | 14659.81 MB | 14659.81 MB |
| Temperature | 70 °C | 70 °C | 70 °C | 67 °C |
| Power (W) | 36.21 | 37.85 | 37.31 | 37.30 |

### Table 3.10: VGG-16, float64

| GPU Specs | Test1 (Cat) | Test2 (Car) | Test3 (Plane) | Test4 (Jellyfish) |
| :--- | :---: | :---: | :---: | :---: |
| GPU Name | Tesla T4 | Tesla T4 | Tesla T4 | Tesla T4 |
| Memory (Total) | 15360 MB | 15360 MB | 15360 MB | 15360 MB |
| Memory (Used) | 2250.19 MB | 2250.19 MB | 2250.19 MB | 2250.19 MB |
| Memory (Free) | 13109.81 MB | 13109.81 MB | 13109.81 MB | 13109.81 MB |
| Temperature | 77 °C | 77 °C | 77 °C | 77 °C |
| Power (W) | 67.51 | 67.40 | 67.10 | 68.22 |

### Table 3.11: VGG-16, float32

| GPU Specs | Test1 (Cat) | Test2 (Car) | Test3 (Plane) | Test4 (Jellyfish) |
| :--- | :---: | :---: | :---: | :---: |
| GPU Name | Tesla T4 | Tesla T4 | Tesla T4 | Tesla T4 |
| Memory (Total) | 15360 MB | 15360 MB | 15360 MB | 15360 MB |
| Memory (Used) | 2762.19 MB | 2762.19 MB | 2762.19 MB | 2762.19 MB |
| Memory (Free) | 12597.81 MB | 12597.81 MB | 12597.81 MB | 12597.81 MB |
| Temperature | 78 °C | 78 °C | 78 °C | 77 °C |
| Power (W) | 66.63 | 65.68 | 65.75 | 66.72 |

### Table 3.12: VGG-16, float16

| GPU Specs | Test1 (Cat) | Test2 (Car) | Test3 (Plane) | Test4 (Jellyfish) |
| :--- | :---: | :---: | :---: | :---: |
| GPU Name | Tesla T4 | Tesla T4 | Tesla T4 | Tesla T4 |
| Memory (Total) | 15360 MB | 15360 MB | 15360 MB | 15360 MB |
| Memory (Used) | 2368.19 MB | 2368.19 MB | 2368.19 MB | 2368.19 MB |
| Memory (Free) | 12991.81 MB | 12991.81 MB | 12991.81 MB | 12991.81 MB |
| Temperature | 77 °C | 77 °C | 77 °C | 77 °C |
| Power (W) | 66.78 | 65.21 | 65.38 | 67.10 |

## Q4. Best Performance Results (one image test: Cat)

Best = data type with the highest energy efficiency for each model.

| Model                   | Image | # of MACs | # of Parameters | Data type | Throughput (GOP/s) | Energy Efficiency (GOP/s/W) |
| :---------------------- | :---: | :-------: | :-------------: | :-------: | :----------------: | :-------------------------: |
| ResNet-18               | Cat   | 1.824 G   | 11.690 M        | float16   | 434.36             | 9.846                       |
| MobileNet-V2            | Cat   | 327.487 M | 3.505 M         | float32   | 38.26              | 1.139                       |
| SqueezeNet 1.0          | Cat   | 819.095 M | 1.248 M         | float16   | 244.46             | 6.752                       |
| VGG-16 (BN, from scratch) | Cat | 15.524 G  | 138.366 M       | float16   | 2841.37            | 42.547                      |

## Full benchmarking results (all images, all data types)

| Model | Data type | Metric | Cat | Car | Plane | Jellyfish |
| :---- | :-------: | :----- | --: | --: | ----: | --------: |
| ResNet-18 | float64 | GOP/s | 48.20 | 48.10 | 48.16 | 48.04 |
| | | GOP/s/W | 0.854 | 0.807 | 0.834 | 0.795 |
| | float32 | GOP/s | 560.32 | 524.31 | 534.28 | 547.43 |
| | | GOP/s/W | 8.286 | 7.884 | 7.975 | 8.072 |
| | float16 | GOP/s | 434.36 | 393.17 | 401.60 | 430.91 |
| | | GOP/s/W | 9.846 | 8.835 | 9.146 | 9.475 |
| MobileNet-V2 | float64 | GOP/s | 38.74 | 34.55 | 35.87 | 37.97 |
| | | GOP/s/W | 0.590 | 0.527 | 0.547 | 0.569 |
| | float32 | GOP/s | 38.26 | 34.81 | 35.46 | 37.56 |
| | | GOP/s/W | 1.139 | 0.987 | 0.994 | 1.093 |
| | float16 | GOP/s | 32.61 | 28.81 | 30.17 | 32.05 |
| | | GOP/s/W | 1.050 | 0.866 | 0.904 | 1.016 |
| SqueezeNet 1.0 | float64 | GOP/s | 68.51 | 67.56 | 67.91 | 68.12 |
| | | GOP/s/W | 1.025 | 0.995 | 1.001 | 0.993 |
| | float32 | GOP/s | 266.77 | 245.93 | 248.61 | 270.11 |
| | | GOP/s/W | 4.818 | 4.846 | 4.820 | 4.645 |
| | float16 | GOP/s | 244.46 | 223.69 | 228.54 | 240.76 |
| | | GOP/s/W | 6.752 | 5.910 | 6.125 | 6.455 |
| VGG-16 | float64 | GOP/s | 70.94 | 69.32 | 69.65 | 69.76 |
| | | GOP/s/W | 1.051 | 1.028 | 1.038 | 1.023 |
| | float32 | GOP/s | 1415.45 | 1343.92 | 1353.34 | 1387.42 |
| | | GOP/s/W | 21.244 | 20.461 | 20.584 | 20.793 |
| | float16 | GOP/s | 2841.37 | 2674.53 | 2692.10 | 2765.94 |
| | | GOP/s/W | 42.547 | 41.017 | 41.179 | 41.221 |

Average power during each run (W):

| Model | float64 | float32 | float16 |
| :---- | :-----: | :-----: | :-----: |
| ResNet-18 (Cat) | 56.42 | 67.62 | 44.12 |
| MobileNet-V2 (Cat) | 65.61 | 33.58 | 31.05 |
| SqueezeNet 1.0 (Cat) | 66.84 | 55.37 | 36.21 |
| VGG-16 (Cat) | 67.51 | 66.63 | 66.78 |
