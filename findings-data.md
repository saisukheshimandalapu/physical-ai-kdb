# Findings data: lake snapshots 223 -> 230

actions: 7; unlogged changes: 0

## Rows per table

| table | added | changed | removed |
|---|---|---|---|
| datasets | 3 | 3 | 0 |
| kdb.media | 2 | 0 | 0 |
| models | 4 | 8 | 0 |
| papers | 1 | 0 | 0 |
| results | 318 | 0 | 0 |
| trained_on | 4 | 3 | 0 |

## Changed rows in datasets

- `https://data.aegean.ai/vla/sm14567/datasets/libero` (LIBERO): aliases +['original LIBERO benchmark']; collection: ['https://kdb.aegean.ai/datasets/collection/human-collected', 'https://kdb.aegean.ai/datasets/collection/programmatically-generated', 'https://kdb.aegean.ai/datasets/collection/simulated', 'https://kdb.aegean.ai/vla-datasets/collection/teleoperation'] -> ['https://kdb.aegean.ai/datasets/collection/human-collected', 'https://kdb.aegean.ai/datasets/collection/programmatically-generated', 'https://kdb.aegean.ai/datasets/collection/simulated', 'https://kdb.aegean.ai/vla-datasets/collection/simulated-teleoperation', 'https://kdb.aegean.ai/vla-datasets/collection/teleoperation']; evidence +3 from LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models (arXiv 2510.13626); tasks: ['https://kdb.aegean.ai/robotics/tasks/long-horizon-manipulation', 'https://kdb.aegean.ai/robotics/tasks/manipulation'] -> ['https://kdb.aegean.ai/robotics/tasks/articulated-object-manipulation', 'https://kdb.aegean.ai/robotics/tasks/long-horizon-manipulation', 'https://kdb.aegean.ai/robotics/tasks/manipulation']
- `https://data.aegean.ai/vla/sm14567/datasets/open-x-embodiment` (Open X-Embodiment): evidence +1 from LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models (arXiv 2510.13626)
- `https://data.aegean.ai/vla/sm14567/datasets/pi0-pre-training-mixture` (π0 pre-training mixture): aliases +['mixture dataset']; evidence +1 from LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models (arXiv 2510.13626)

## Changed rows in models

- `https://data.aegean.ai/vla/sm14567/models/diffusion-policy` (Diffusion Policy): aliases +['+ PT', 'OpenVLA-OFT + PT']; evidence +1 from LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models (arXiv 2510.13626)
- `https://data.aegean.ai/vla/sm14567/models/nora` (NORA): evidence +6 from LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models (arXiv 2510.13626)
- `https://data.aegean.ai/vla/sm14567/models/openvla` (OpenVLA): aliases +['OpenVLA (baseline)']; evidence +7 from LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models (arXiv 2510.13626)
- `https://data.aegean.ai/vla/sm14567/models/openvla-oft` (OpenVLA-OFT+): aliases +['OpenVLA-OFTs']; evidence +7 from LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models (arXiv 2510.13626)
- `https://data.aegean.ai/vla/sm14567/models/pi-0` (π 0): evidence +5 from LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models (arXiv 2510.13626)
- `https://data.aegean.ai/vla/sm14567/models/pi0-fast` (π0-FAST): evidence +5 from LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models (arXiv 2510.13626)
- `https://data.aegean.ai/vla/sm14567/models/prismatic-7b` (Prismatic-7B): evidence +1 from LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models (arXiv 2510.13626)
- `https://data.aegean.ai/vla/sm14567/models/univla` (UniVLA): evidence +6 from LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models (arXiv 2510.13626)

## Changed rows in trained_on

- `https://data.aegean.ai/vla/sm14567/trained-on/nora--open-x-embodiment--pretraining` (): evidence +1 from LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models (arXiv 2510.13626)
- `https://data.aegean.ai/vla/sm14567/trained-on/openvla--open-x-embodiment--pretraining` (): evidence +1 from LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models (arXiv 2510.13626)
- `https://data.aegean.ai/vla/sm14567/trained-on/pi-0--pi0-pre-training-mixture--pretraining` (): evidence +1 from LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models (arXiv 2510.13626)

## Added rows (by table)


### datasets (3)

- `generalized-training-dataset` generalized training dataset
- `libero-plus` LIBERO-Plus
- `libero-plus-training-dataset` LIBERO-Plus training dataset

### models (4)

- `openvla-oft-m` OpenVLA-OFT_m
- `openvla-oft-w` OpenVLA-OFT_w
- `ript-vla` RIPT-VLA
- `worldvla` WorldVLA

### papers (1)

- `2510.13626` LIBERO-Plus: In-depth Robustness Analysis of Vision-Language- Action Models

### results (318)

by suite / perturbation: libero-plus / robot-initial-state 41; libero-plus / object-layout 41; libero-plus / camera-viewpoint 41; libero-plus / language-instruction 41; libero-plus / light-conditions 41; libero-plus / background-texture 41; libero-plus / sensor-noise 41; libero-plus / none 31

by model: OpenVLA 31; NORA 31; WorldVLA 31; UniVLA 31; RIPT-VLA 31; OpenVLA-OFT+ 31; OpenVLA-OFT_w 31; OpenVLA-OFT_m 31; π 0 31; π0-FAST 31; Diffusion Policy 8

- `p3-c1` OpenVLA | libero-plus | - | 76.5 task success rate (%) | p.3
- `p3-c10` OpenVLA | libero-plus | robot-initial-state | 72.4 absolute performance drop (%) | p.3
- `p3-c100` NORA | libero-plus | object-layout | 63.9 task success rate (%) | p.3
- `p3-c101` NORA | libero-plus | camera-viewpoint | 83.9 absolute performance drop (%) | p.3
- `p3-c102` NORA | libero-plus | robot-initial-state | 46.8 absolute performance drop (%) | p.3
- `p3-c103` NORA | libero-plus | language-instruction | 20.9 absolute performance drop (%) | p.3
- `p3-c104` NORA | libero-plus | light-conditions | 56.9 absolute performance drop (%) | p.3
- `p3-c105` NORA | libero-plus | background-texture | 37.4 absolute performance drop (%) | p.3
- `p3-c106` NORA | libero-plus | sensor-noise | 70.3 absolute performance drop (%) | p.3
- `p3-c107` NORA | libero-plus | object-layout | 24.0 absolute performance drop (%) | p.3
- `p3-c108` WorldVLA | libero-plus | - | 79.1 task success rate (%) | p.3
- `p3-c109` WorldVLA | libero-plus | camera-viewpoint | 0.3 task success rate (%) | p.3
- `p3-c11` OpenVLA | libero-plus | language-instruction | 49.7 absolute performance drop (%) | p.3
- `p3-c110` WorldVLA | libero-plus | robot-initial-state | 30.2 task success rate (%) | p.3
- `p3-c111` WorldVLA | libero-plus | language-instruction | 44.2 task success rate (%) | p.3
- `p3-c112` WorldVLA | libero-plus | light-conditions | 29.4 task success rate (%) | p.3
- `p3-c113` WorldVLA | libero-plus | background-texture | 14.5 task success rate (%) | p.3
- `p3-c114` WorldVLA | libero-plus | sensor-noise | 12.2 task success rate (%) | p.3
- `p3-c115` WorldVLA | libero-plus | object-layout | 39.4 task success rate (%) | p.3
- `p3-c116` WorldVLA | libero-plus | camera-viewpoint | 78.8 absolute performance drop (%) | p.3
- `p3-c117` WorldVLA | libero-plus | robot-initial-state | 48.9 absolute performance drop (%) | p.3
- `p3-c118` WorldVLA | libero-plus | language-instruction | 34.9 absolute performance drop (%) | p.3
- `p3-c119` WorldVLA | libero-plus | light-conditions | 49.7 absolute performance drop (%) | p.3
- `p3-c12` OpenVLA | libero-plus | light-conditions | 72.1 absolute performance drop (%) | p.3
- `p3-c120` WorldVLA | libero-plus | background-texture | 64.6 absolute performance drop (%) | p.3
- `p3-c121` WorldVLA | libero-plus | sensor-noise | 66.9 absolute performance drop (%) | p.3
- `p3-c122` WorldVLA | libero-plus | object-layout | 39.7 absolute performance drop (%) | p.3
- `p3-c123` UniVLA | libero-plus | - | 95.2 task success rate (%) | p.3
- `p3-c124` UniVLA | libero-plus | camera-viewpoint | 4.3 task success rate (%) | p.3
- `p3-c125` UniVLA | libero-plus | robot-initial-state | 50.3 task success rate (%) | p.3
- `p3-c126` UniVLA | libero-plus | language-instruction | 71.8 task success rate (%) | p.3
- `p3-c127` UniVLA | libero-plus | light-conditions | 59.1 task success rate (%) | p.3
- `p3-c128` UniVLA | libero-plus | background-texture | 80.0 task success rate (%) | p.3
- `p3-c129` UniVLA | libero-plus | sensor-noise | 25.3 task success rate (%) | p.3
- `p3-c13` OpenVLA | libero-plus | background-texture | 51.2 absolute performance drop (%) | p.3
- `p3-c130` UniVLA | libero-plus | object-layout | 34.3 task success rate (%) | p.3
- `p3-c131` UniVLA | libero-plus | camera-viewpoint | 90.9 absolute performance drop (%) | p.3
- `p3-c132` UniVLA | libero-plus | robot-initial-state | 44.9 absolute performance drop (%) | p.3
- `p3-c133` UniVLA | libero-plus | language-instruction | 23.4 absolute performance drop (%) | p.3
- `p3-c134` UniVLA | libero-plus | light-conditions | 36.1 absolute performance drop (%) | p.3
- `p3-c135` UniVLA | libero-plus | background-texture | 15.2 absolute performance drop (%) | p.3
- `p3-c136` UniVLA | libero-plus | sensor-noise | 69.9 absolute performance drop (%) | p.3
- `p3-c137` UniVLA | libero-plus | object-layout | 60.9 absolute performance drop (%) | p.3
- `p3-c138` RIPT-VLA | libero-plus | - | 97.5 task success rate (%) | p.3
- `p3-c139` RIPT-VLA | libero-plus | camera-viewpoint | 58.3 task success rate (%) | p.3
- `p3-c14` OpenVLA | libero-plus | sensor-noise | 57.2 absolute performance drop (%) | p.3
- `p3-c140` RIPT-VLA | libero-plus | robot-initial-state | 36.7 task success rate (%) | p.3
- `p3-c141` RIPT-VLA | libero-plus | language-instruction | 80.1 task success rate (%) | p.3
- `p3-c142` RIPT-VLA | libero-plus | light-conditions | 87.9 task success rate (%) | p.3
- `p3-c143` RIPT-VLA | libero-plus | background-texture | 90.4 task success rate (%) | p.3
- `p3-c144` RIPT-VLA | libero-plus | sensor-noise | 73.8 task success rate (%) | p.3
- `p3-c145` RIPT-VLA | libero-plus | object-layout | 76.5 task success rate (%) | p.3
- `p3-c146` RIPT-VLA | libero-plus | camera-viewpoint | 39.2 absolute performance drop (%) | p.3
- `p3-c147` RIPT-VLA | libero-plus | robot-initial-state | 60.8 absolute performance drop (%) | p.3
- `p3-c148` RIPT-VLA | libero-plus | language-instruction | 17.4 absolute performance drop (%) | p.3
- `p3-c149` RIPT-VLA | libero-plus | light-conditions | 9.6 absolute performance drop (%) | p.3
- `p3-c15` OpenVLA | libero-plus | object-layout | 44.9 absolute performance drop (%) | p.3
- `p3-c150` RIPT-VLA | libero-plus | background-texture | 7.1 absolute performance drop (%) | p.3
- `p3-c151` RIPT-VLA | libero-plus | sensor-noise | 23.7 absolute performance drop (%) | p.3
- `p3-c152` RIPT-VLA | libero-plus | object-layout | 21.0 absolute performance drop (%) | p.3
- `p3-c16` OpenVLA-OFT+ | libero-plus | - | 97.1 task success rate (%) | p.3
- `p3-c17` OpenVLA-OFT+ | libero-plus | camera-viewpoint | 59.7 task success rate (%) | p.3
- `p3-c18` OpenVLA-OFT+ | libero-plus | robot-initial-state | 37.2 task success rate (%) | p.3
- `p3-c19` OpenVLA-OFT+ | libero-plus | language-instruction | 81.5 task success rate (%) | p.3
- `p3-c2` OpenVLA | libero-plus | camera-viewpoint | 1.1 task success rate (%) | p.3
- `p3-c20` OpenVLA-OFT+ | libero-plus | light-conditions | 85.8 task success rate (%) | p.3
- `p3-c21` OpenVLA-OFT+ | libero-plus | background-texture | 92.4 task success rate (%) | p.3
- `p3-c22` OpenVLA-OFT+ | libero-plus | sensor-noise | 76.7 task success rate (%) | p.3
- `p3-c23` OpenVLA-OFT+ | libero-plus | object-layout | 77.1 task success rate (%) | p.3
- `p3-c24` OpenVLA-OFT+ | libero-plus | camera-viewpoint | 37.4 absolute performance drop (%) | p.3
- `p3-c25` OpenVLA-OFT+ | libero-plus | robot-initial-state | 59.9 absolute performance drop (%) | p.3
- `p3-c26` OpenVLA-OFT+ | libero-plus | language-instruction | 15.6 absolute performance drop (%) | p.3
- `p3-c27` OpenVLA-OFT+ | libero-plus | light-conditions | 11.3 absolute performance drop (%) | p.3
- `p3-c28` OpenVLA-OFT+ | libero-plus | background-texture | 4.7 absolute performance drop (%) | p.3
- `p3-c29` OpenVLA-OFT+ | libero-plus | sensor-noise | 20.4 absolute performance drop (%) | p.3
- `p3-c3` OpenVLA | libero-plus | robot-initial-state | 4.1 task success rate (%) | p.3
- `p3-c30` OpenVLA-OFT+ | libero-plus | object-layout | 20.0 absolute performance drop (%) | p.3
- `p3-c31` OpenVLA-OFT_w | libero-plus | - | 95.3 task success rate (%) | p.3
- `p3-c32` OpenVLA-OFT_w | libero-plus | camera-viewpoint | 16.8 task success rate (%) | p.3
- `p3-c33` OpenVLA-OFT_w | libero-plus | robot-initial-state | 43.7 task success rate (%) | p.3
- `p3-c34` OpenVLA-OFT_w | libero-plus | language-instruction | 73.2 task success rate (%) | p.3
- `p3-c35` OpenVLA-OFT_w | libero-plus | light-conditions | 68.2 task success rate (%) | p.3
- `p3-c36` OpenVLA-OFT_w | libero-plus | background-texture | 92.5 task success rate (%) | p.3
- `p3-c37` OpenVLA-OFT_w | libero-plus | sensor-noise | 51.4 task success rate (%) | p.3
- `p3-c38` OpenVLA-OFT_w | libero-plus | object-layout | 72.3 task success rate (%) | p.3
- `p3-c39` OpenVLA-OFT_w | libero-plus | camera-viewpoint | 78.5 absolute performance drop (%) | p.3
- `p3-c4` OpenVLA | libero-plus | language-instruction | 26.8 task success rate (%) | p.3
- `p3-c40` OpenVLA-OFT_w | libero-plus | robot-initial-state | 51.6 absolute performance drop (%) | p.3
- `p3-c41` OpenVLA-OFT_w | libero-plus | language-instruction | 22.1 absolute performance drop (%) | p.3
- `p3-c42` OpenVLA-OFT_w | libero-plus | light-conditions | 27.1 absolute performance drop (%) | p.3
- `p3-c43` OpenVLA-OFT_w | libero-plus | background-texture | 2.8 absolute performance drop (%) | p.3
- `p3-c44` OpenVLA-OFT_w | libero-plus | sensor-noise | 43.9 absolute performance drop (%) | p.3
- `p3-c45` OpenVLA-OFT_w | libero-plus | object-layout | 23.0 absolute performance drop (%) | p.3
- `p3-c46` OpenVLA-OFT_m | libero-plus | - | 97.6 task success rate (%) | p.3
- `p3-c47` OpenVLA-OFT_m | libero-plus | camera-viewpoint | 57.9 task success rate (%) | p.3
- `p3-c48` OpenVLA-OFT_m | libero-plus | robot-initial-state | 30.6 task success rate (%) | p.3
- `p3-c49` OpenVLA-OFT_m | libero-plus | language-instruction | 83.6 task success rate (%) | p.3
- `p3-c5` OpenVLA | libero-plus | light-conditions | 4.4 task success rate (%) | p.3
- `p3-c50` OpenVLA-OFT_m | libero-plus | light-conditions | 91.6 task success rate (%) | p.3
- `p3-c51` OpenVLA-OFT_m | libero-plus | background-texture | 83.6 task success rate (%) | p.3
- `p3-c52` OpenVLA-OFT_m | libero-plus | sensor-noise | 76.3 task success rate (%) | p.3
- `p3-c53` OpenVLA-OFT_m | libero-plus | object-layout | 73.2 task success rate (%) | p.3
- `p3-c54` OpenVLA-OFT_m | libero-plus | camera-viewpoint | 39.7 absolute performance drop (%) | p.3
- `p3-c55` OpenVLA-OFT_m | libero-plus | robot-initial-state | 67.0 absolute performance drop (%) | p.3
- `p3-c56` OpenVLA-OFT_m | libero-plus | language-instruction | 14.0 absolute performance drop (%) | p.3
- `p3-c57` OpenVLA-OFT_m | libero-plus | light-conditions | 6.0 absolute performance drop (%) | p.3
- `p3-c58` OpenVLA-OFT_m | libero-plus | background-texture | 14.0 absolute performance drop (%) | p.3
- `p3-c59` OpenVLA-OFT_m | libero-plus | sensor-noise | 21.3 absolute performance drop (%) | p.3
- `p3-c6` OpenVLA | libero-plus | background-texture | 25.3 task success rate (%) | p.3
- `p3-c60` OpenVLA-OFT_m | libero-plus | object-layout | 24.4 absolute performance drop (%) | p.3
- `p3-c62` π 0 | libero-plus | - | 94.2 task success rate (%) | p.3
- `p3-c63` π 0 | libero-plus | camera-viewpoint | 15.8 task success rate (%) | p.3
- `p3-c64` π 0 | libero-plus | robot-initial-state | 6.6 task success rate (%) | p.3
- `p3-c65` π 0 | libero-plus | language-instruction | 61.0 task success rate (%) | p.3
- `p3-c66` π 0 | libero-plus | light-conditions | 79.6 task success rate (%) | p.3
- `p3-c67` π 0 | libero-plus | background-texture | 78.5 task success rate (%) | p.3
- `p3-c68` π 0 | libero-plus | sensor-noise | 79.4 task success rate (%) | p.3
- `p3-c69` π 0 | libero-plus | object-layout | 70.4 task success rate (%) | p.3
- `p3-c7` OpenVLA | libero-plus | sensor-noise | 19.3 task success rate (%) | p.3
- `p3-c70` π 0 | libero-plus | camera-viewpoint | 78.4 absolute performance drop (%) | p.3
- `p3-c71` π 0 | libero-plus | robot-initial-state | 87.6 absolute performance drop (%) | p.3
- `p3-c72` π 0 | libero-plus | language-instruction | 33.2 absolute performance drop (%) | p.3
- `p3-c73` π 0 | libero-plus | light-conditions | 14.6 absolute performance drop (%) | p.3
- `p3-c74` π 0 | libero-plus | background-texture | 15.7 absolute performance drop (%) | p.3
- `p3-c75` π 0 | libero-plus | sensor-noise | 14.8 absolute performance drop (%) | p.3
- `p3-c76` π 0 | libero-plus | object-layout | 23.8 absolute performance drop (%) | p.3
- `p3-c78` π0-FAST | libero-plus | - | 85.5 task success rate (%) | p.3
- `p3-c79` π0-FAST | libero-plus | camera-viewpoint | 66.4 task success rate (%) | p.3
- `p3-c8` OpenVLA | libero-plus | object-layout | 31.6 task success rate (%) | p.3
- `p3-c80` π0-FAST | libero-plus | robot-initial-state | 24.8 task success rate (%) | p.3
- `p3-c81` π0-FAST | libero-plus | language-instruction | 63.3 task success rate (%) | p.3
- `p3-c82` π0-FAST | libero-plus | light-conditions | 73.0 task success rate (%) | p.3
- `p3-c83` π0-FAST | libero-plus | background-texture | 67.7 task success rate (%) | p.3
- `p3-c84` π0-FAST | libero-plus | sensor-noise | 75.8 task success rate (%) | p.3
- `p3-c85` π0-FAST | libero-plus | object-layout | 70.3 task success rate (%) | p.3
- `p3-c86` π0-FAST | libero-plus | camera-viewpoint | 19.1 absolute performance drop (%) | p.3
- `p3-c87` π0-FAST | libero-plus | robot-initial-state | 60.7 absolute performance drop (%) | p.3
- `p3-c88` π0-FAST | libero-plus | language-instruction | 22.2 absolute performance drop (%) | p.3
- `p3-c89` π0-FAST | libero-plus | light-conditions | 12.5 absolute performance drop (%) | p.3
- `p3-c9` OpenVLA | libero-plus | camera-viewpoint | 75.4 absolute performance drop (%) | p.3
- `p3-c90` π0-FAST | libero-plus | background-texture | 17.8 absolute performance drop (%) | p.3
- `p3-c91` π0-FAST | libero-plus | sensor-noise | 9.7 absolute performance drop (%) | p.3
- `p3-c92` π0-FAST | libero-plus | object-layout | 15.2 absolute performance drop (%) | p.3
- `p3-c93` NORA | libero-plus | - | 87.9 task success rate (%) | p.3
- `p3-c94` NORA | libero-plus | camera-viewpoint | 4.0 task success rate (%) | p.3
- `p3-c95` NORA | libero-plus | robot-initial-state | 41.1 task success rate (%) | p.3
- `p3-c96` NORA | libero-plus | language-instruction | 67.0 task success rate (%) | p.3
- `p3-c97` NORA | libero-plus | light-conditions | 31.0 task success rate (%) | p.3
- `p3-c98` NORA | libero-plus | background-texture | 50.5 task success rate (%) | p.3
- `p3-c99` NORA | libero-plus | sensor-noise | 17.6 task success rate (%) | p.3
- `p31-c113` OpenVLA-OFT_w | libero-plus | camera-viewpoint | 10.4 success rate (%) | p.31
- `p31-c114` OpenVLA-OFT_w | libero-plus | robot-initial-state | 38.6 success rate (%) | p.31
- `p31-c115` OpenVLA-OFT_w | libero-plus | language-instruction | 70.5 success rate (%) | p.31
- `p31-c116` OpenVLA-OFT_w | libero-plus | light-conditions | 76.8 success rate (%) | p.31
- `p31-c117` OpenVLA-OFT_w | libero-plus | background-texture | 93.6 success rate (%) | p.31
- `p31-c118` OpenVLA-OFT_w | libero-plus | sensor-noise | 49.9 success rate (%) | p.31
- `p31-c119` OpenVLA-OFT_w | libero-plus | object-layout | 69.9 success rate (%) | p.31
- `p31-c120` OpenVLA-OFT_w | libero-plus | - | 55.8 success rate (%) averaged over perturbations | p.31
- `p31-c153` OpenVLA-OFT_m | libero-plus | camera-viewpoint | 55.6 success rate (%) | p.31
- `p31-c154` OpenVLA-OFT_m | libero-plus | robot-initial-state | 21.7 success rate (%) | p.31
- `p31-c155` OpenVLA-OFT_m | libero-plus | language-instruction | 81.0 success rate (%) | p.31
- `p31-c156` OpenVLA-OFT_m | libero-plus | light-conditions | 92.7 success rate (%) | p.31
- `p31-c157` OpenVLA-OFT_m | libero-plus | background-texture | 91.0 success rate (%) | p.31
- `p31-c158` OpenVLA-OFT_m | libero-plus | sensor-noise | 78.6 success rate (%) | p.31
- `p31-c159` OpenVLA-OFT_m | libero-plus | object-layout | 68.7 success rate (%) | p.31
- `p31-c160` OpenVLA-OFT_m | libero-plus | - | 67.9 success rate (%) averaged over perturbations | p.31
- `p31-c193` NORA | libero-plus | camera-viewpoint | 2.2 success rate (%) | p.31
- `p31-c194` NORA | libero-plus | robot-initial-state | 37.0 success rate (%) | p.31
- `p31-c195` NORA | libero-plus | language-instruction | 65.1 success rate (%) | p.31
- `p31-c196` NORA | libero-plus | light-conditions | 45.7 success rate (%) | p.31
- `p31-c197` NORA | libero-plus | background-texture | 58.6 success rate (%) | p.31
- `p31-c198` NORA | libero-plus | sensor-noise | 12.8 success rate (%) | p.31
- `p31-c199` NORA | libero-plus | object-layout | 62.1 success rate (%) | p.31
- `p31-c200` NORA | libero-plus | - | 39.0 success rate (%) averaged over perturbations | p.31
- `p31-c233` WorldVLA | libero-plus | camera-viewpoint | 0.1 success rate (%) | p.31
- `p31-c234` WorldVLA | libero-plus | robot-initial-state | 27.9 success rate (%) | p.31
- `p31-c235` WorldVLA | libero-plus | language-instruction | 41.6 success rate (%) | p.31
- `p31-c236` WorldVLA | libero-plus | light-conditions | 43.7 success rate (%) | p.31
- `p31-c237` WorldVLA | libero-plus | background-texture | 17.1 success rate (%) | p.31
- `p31-c238` WorldVLA | libero-plus | sensor-noise | 10.9 success rate (%) | p.31
- `p31-c239` WorldVLA | libero-plus | object-layout | 38.0 success rate (%) | p.31
- `p31-c240` WorldVLA | libero-plus | - | 25.0 success rate (%) averaged over perturbations | p.31
- `p31-c273` UniVLA | libero-plus | camera-viewpoint | 1.8 success rate (%) | p.31
- `p31-c274` UniVLA | libero-plus | robot-initial-state | 46.2 success rate (%) | p.31
- `p31-c275` UniVLA | libero-plus | language-instruction | 69.6 success rate (%) | p.31
- `p31-c276` UniVLA | libero-plus | light-conditions | 69.0 success rate (%) | p.31
- `p31-c277` UniVLA | libero-plus | background-texture | 81.0 success rate (%) | p.31
- `p31-c278` UniVLA | libero-plus | sensor-noise | 21.2 success rate (%) | p.31
- `p31-c279` UniVLA | libero-plus | object-layout | 31.9 success rate (%) | p.31
- `p31-c280` UniVLA | libero-plus | - | 42.9 success rate (%) averaged over perturbations | p.31
- `p31-c33` OpenVLA | libero-plus | camera-viewpoint | 0.8 success rate (%) | p.31
- `p31-c34` OpenVLA | libero-plus | robot-initial-state | 3.5 success rate (%) | p.31
- `p31-c35` OpenVLA | libero-plus | language-instruction | 23.0 success rate (%) | p.31
- `p31-c36` OpenVLA | libero-plus | light-conditions | 8.1 success rate (%) | p.31
- `p31-c37` OpenVLA | libero-plus | background-texture | 34.8 success rate (%) | p.31
- `p31-c38` OpenVLA | libero-plus | sensor-noise | 15.2 success rate (%) | p.31
- `p31-c39` OpenVLA | libero-plus | object-layout | 28.5 success rate (%) | p.31
- `p31-c40` OpenVLA | libero-plus | - | 15.6 success rate (%) averaged over perturbations | p.31
- `p31-c73` OpenVLA-OFT+ | libero-plus | camera-viewpoint | 56.4 success rate (%) | p.31
- `p31-c74` OpenVLA-OFT+ | libero-plus | robot-initial-state | 31.9 success rate (%) | p.31
- `p31-c75` OpenVLA-OFT+ | libero-plus | language-instruction | 79.5 success rate (%) | p.31
- `p31-c76` OpenVLA-OFT+ | libero-plus | light-conditions | 88.7 success rate (%) | p.31
- `p31-c77` OpenVLA-OFT+ | libero-plus | background-texture | 93.3 success rate (%) | p.31
- `p31-c78` OpenVLA-OFT+ | libero-plus | sensor-noise | 75.8 success rate (%) | p.31
- `p31-c79` OpenVLA-OFT+ | libero-plus | object-layout | 74.2 success rate (%) | p.31
- `p31-c80` OpenVLA-OFT+ | libero-plus | - | 69.6 success rate (%) averaged over perturbations | p.31
- `p32-c113` RIPT-VLA | libero-plus | camera-viewpoint | 55.2 success rate (%) | p.32
- `p32-c114` RIPT-VLA | libero-plus | robot-initial-state | 31.2 success rate (%) | p.32
- `p32-c115` RIPT-VLA | libero-plus | language-instruction | 77.5 success rate (%) | p.32
- `p32-c116` RIPT-VLA | libero-plus | light-conditions | 88.3 success rate (%) | p.32
- `p32-c117` RIPT-VLA | libero-plus | background-texture | 91.6 success rate (%) | p.32
- `p32-c118` RIPT-VLA | libero-plus | sensor-noise | 73.5 success rate (%) | p.32
- `p32-c119` RIPT-VLA | libero-plus | object-layout | 74.2 success rate (%) | p.32
- `p32-c120` RIPT-VLA | libero-plus | - | 68.4 success rate (%) averaged over perturbations | p.32
- `p32-c33` π 0 | libero-plus | camera-viewpoint | 13.8 success rate (%) | p.32
- `p32-c34` π 0 | libero-plus | robot-initial-state | 6.0 success rate (%) | p.32
- `p32-c35` π 0 | libero-plus | language-instruction | 58.8 success rate (%) | p.32
- `p32-c36` π 0 | libero-plus | light-conditions | 85.0 success rate (%) | p.32
- `p32-c37` π 0 | libero-plus | background-texture | 81.4 success rate (%) | p.32
- `p32-c38` π 0 | libero-plus | sensor-noise | 79.0 success rate (%) | p.32
- `p32-c39` π 0 | libero-plus | object-layout | 68.8 success rate (%) | p.32
- `p32-c40` π 0 | libero-plus | - | 53.6 success rate (%) averaged over perturbations | p.32
- `p32-c73` π0-FAST | libero-plus | camera-viewpoint | 65.1 success rate (%) | p.32
- `p32-c74` π0-FAST | libero-plus | robot-initial-state | 21.6 success rate (%) | p.32
- `p32-c75` π0-FAST | libero-plus | language-instruction | 61.0 success rate (%) | p.32
- `p32-c76` π0-FAST | libero-plus | light-conditions | 73.2 success rate (%) | p.32
- `p32-c77` π0-FAST | libero-plus | background-texture | 73.2 success rate (%) | p.32
- `p32-c78` π0-FAST | libero-plus | sensor-noise | 74.4 success rate (%) | p.32
- `p32-c79` π0-FAST | libero-plus | object-layout | 68.8 success rate (%) | p.32
- `p32-c80` π0-FAST | libero-plus | - | 61.6 success rate (%) averaged over perturbations | p.32
- `p9-c1` OpenVLA | libero-plus | camera-viewpoint | 0.8 success rate (%) | p.9
- `p9-c10` OpenVLA-OFT+ | libero-plus | robot-initial-state | 31.9 success rate (%) | p.9
- `p9-c11` OpenVLA-OFT+ | libero-plus | language-instruction | 79.5 success rate (%) | p.9
- `p9-c12` OpenVLA-OFT+ | libero-plus | light-conditions | 88.7 success rate (%) | p.9
- `p9-c13` OpenVLA-OFT+ | libero-plus | background-texture | 93.3 success rate (%) | p.9
- `p9-c14` OpenVLA-OFT+ | libero-plus | sensor-noise | 75.8 success rate (%) | p.9
- `p9-c15` OpenVLA-OFT+ | libero-plus | object-layout | 74.2 success rate (%) | p.9
- `p9-c16` OpenVLA-OFT+ | libero-plus | - | 69.6 success rate (%) | p.9
- `p9-c17` OpenVLA-OFT_w | libero-plus | camera-viewpoint | 10.4 success rate (%) | p.9
- `p9-c18` OpenVLA-OFT_w | libero-plus | robot-initial-state | 38.7 success rate (%) | p.9
- `p9-c19` OpenVLA-OFT_w | libero-plus | language-instruction | 70.5 success rate (%) | p.9
- `p9-c2` OpenVLA | libero-plus | robot-initial-state | 3.5 success rate (%) | p.9
- `p9-c20` OpenVLA-OFT_w | libero-plus | light-conditions | 76.8 success rate (%) | p.9
- `p9-c21` OpenVLA-OFT_w | libero-plus | background-texture | 93.6 success rate (%) | p.9
- `p9-c22` OpenVLA-OFT_w | libero-plus | sensor-noise | 49.9 success rate (%) | p.9
- `p9-c23` OpenVLA-OFT_w | libero-plus | object-layout | 69.9 success rate (%) | p.9
- `p9-c24` OpenVLA-OFT_w | libero-plus | - | 55.8 success rate (%) | p.9
- `p9-c25` NORA | libero-plus | camera-viewpoint | 2.2 success rate (%) | p.9
- `p9-c26` NORA | libero-plus | robot-initial-state | 37.0 success rate (%) | p.9
- `p9-c27` NORA | libero-plus | language-instruction | 65.1 success rate (%) | p.9
- `p9-c28` NORA | libero-plus | light-conditions | 45.7 success rate (%) | p.9
- `p9-c29` NORA | libero-plus | background-texture | 58.6 success rate (%) | p.9
- `p9-c3` OpenVLA | libero-plus | language-instruction | 23.0 success rate (%) | p.9
- `p9-c30` NORA | libero-plus | sensor-noise | 12.8 success rate (%) | p.9
- `p9-c31` NORA | libero-plus | object-layout | 62.1 success rate (%) | p.9
- `p9-c32` NORA | libero-plus | - | 39.0 success rate (%) | p.9
- `p9-c33` WorldVLA | libero-plus | camera-viewpoint | 0.1 success rate (%) | p.9
- `p9-c34` WorldVLA | libero-plus | robot-initial-state | 27.9 success rate (%) | p.9
- `p9-c35` WorldVLA | libero-plus | language-instruction | 41.6 success rate (%) | p.9
- `p9-c36` WorldVLA | libero-plus | light-conditions | 43.7 success rate (%) | p.9
- `p9-c37` WorldVLA | libero-plus | background-texture | 17.1 success rate (%) | p.9
- `p9-c38` WorldVLA | libero-plus | sensor-noise | 10.9 success rate (%) | p.9
- `p9-c39` WorldVLA | libero-plus | object-layout | 38.0 success rate (%) | p.9
- `p9-c4` OpenVLA | libero-plus | light-conditions | 8.1 success rate (%) | p.9
- `p9-c40` WorldVLA | libero-plus | - | 25.0 success rate (%) | p.9
- `p9-c41` UniVLA | libero-plus | camera-viewpoint | 1.8 success rate (%) | p.9
- `p9-c42` UniVLA | libero-plus | robot-initial-state | 46.2 success rate (%) | p.9
- `p9-c43` UniVLA | libero-plus | language-instruction | 69.6 success rate (%) | p.9
- `p9-c44` UniVLA | libero-plus | light-conditions | 69.0 success rate (%) | p.9
- `p9-c45` UniVLA | libero-plus | background-texture | 81.0 success rate (%) | p.9
- `p9-c46` UniVLA | libero-plus | sensor-noise | 21.2 success rate (%) | p.9
- `p9-c47` UniVLA | libero-plus | object-layout | 31.9 success rate (%) | p.9
- `p9-c48` UniVLA | libero-plus | - | 42.9 success rate (%) | p.9
- `p9-c5` OpenVLA | libero-plus | background-texture | 34.8 success rate (%) | p.9
- `p9-c50` π 0 | libero-plus | camera-viewpoint | 13.8 success rate (%) | p.9
- `p9-c51` π 0 | libero-plus | robot-initial-state | 6.0 success rate (%) | p.9
- `p9-c52` π 0 | libero-plus | language-instruction | 58.8 success rate (%) | p.9
- `p9-c53` π 0 | libero-plus | light-conditions | 85.0 success rate (%) | p.9
- `p9-c54` π 0 | libero-plus | background-texture | 81.4 success rate (%) | p.9
- `p9-c55` π 0 | libero-plus | sensor-noise | 79.0 success rate (%) | p.9
- `p9-c56` π 0 | libero-plus | object-layout | 68.9 success rate (%) | p.9
- `p9-c57` π 0 | libero-plus | - | 53.6 success rate (%) | p.9
- `p9-c59` π0-FAST | libero-plus | camera-viewpoint | 65.1 success rate (%) | p.9
- `p9-c6` OpenVLA | libero-plus | sensor-noise | 15.2 success rate (%) | p.9
- `p9-c60` π0-FAST | libero-plus | robot-initial-state | 21.6 success rate (%) | p.9
- `p9-c61` π0-FAST | libero-plus | language-instruction | 61.0 success rate (%) | p.9
- `p9-c62` π0-FAST | libero-plus | light-conditions | 73.2 success rate (%) | p.9
- `p9-c63` π0-FAST | libero-plus | background-texture | 73.2 success rate (%) | p.9
- `p9-c64` π0-FAST | libero-plus | sensor-noise | 74.4 success rate (%) | p.9
- `p9-c65` π0-FAST | libero-plus | object-layout | 68.8 success rate (%) | p.9
- `p9-c66` π0-FAST | libero-plus | - | 61.6 success rate (%) | p.9
- `p9-c67` RIPT-VLA | libero-plus | camera-viewpoint | 55.2 success rate (%) | p.9
- `p9-c68` RIPT-VLA | libero-plus | robot-initial-state | 31.2 success rate (%) | p.9
- `p9-c69` RIPT-VLA | libero-plus | language-instruction | 77.6 success rate (%) | p.9
- `p9-c7` OpenVLA | libero-plus | object-layout | 28.5 success rate (%) | p.9
- `p9-c70` RIPT-VLA | libero-plus | light-conditions | 88.4 success rate (%) | p.9
- `p9-c71` RIPT-VLA | libero-plus | background-texture | 91.6 success rate (%) | p.9
- `p9-c72` RIPT-VLA | libero-plus | sensor-noise | 73.5 success rate (%) | p.9
- `p9-c73` RIPT-VLA | libero-plus | object-layout | 74.2 success rate (%) | p.9
- `p9-c74` RIPT-VLA | libero-plus | - | 68.4 success rate (%) | p.9
- `p9-c75` OpenVLA-OFT_m | libero-plus | camera-viewpoint | 55.6 success rate (%) | p.9
- `p9-c76` OpenVLA-OFT_m | libero-plus | robot-initial-state | 21.7 success rate (%) | p.9
- `p9-c77` OpenVLA-OFT_m | libero-plus | language-instruction | 81.0 success rate (%) | p.9
- `p9-c78` OpenVLA-OFT_m | libero-plus | light-conditions | 92.7 success rate (%) | p.9
- `p9-c79` OpenVLA-OFT_m | libero-plus | background-texture | 91.0 success rate (%) | p.9
- `p9-c8` OpenVLA | libero-plus | - | 15.6 success rate (%) | p.9
- `p9-c80` OpenVLA-OFT_m | libero-plus | sensor-noise | 78.6 success rate (%) | p.9
- `p9-c81` OpenVLA-OFT_m | libero-plus | object-layout | 68.7 success rate (%) | p.9
- `p9-c82` OpenVLA-OFT_m | libero-plus | - | 67.9 success rate (%) | p.9
- `p9-c83` Diffusion Policy | libero-plus | camera-viewpoint | 92.8 success rate (%) | p.9
- `p9-c84` Diffusion Policy | libero-plus | robot-initial-state | 30.3 success rate (%) | p.9
- `p9-c85` Diffusion Policy | libero-plus | language-instruction | 85.8 success rate (%) | p.9
- `p9-c86` Diffusion Policy | libero-plus | light-conditions | 94.9 success rate (%) | p.9
- `p9-c87` Diffusion Policy | libero-plus | background-texture | 93.9 success rate (%) | p.9
- `p9-c88` Diffusion Policy | libero-plus | sensor-noise | 89.3 success rate (%) | p.9
- `p9-c89` Diffusion Policy | libero-plus | object-layout | 77.6 success rate (%) | p.9
- `p9-c9` OpenVLA-OFT+ | libero-plus | camera-viewpoint | 56.4 success rate (%) | p.9
- `p9-c90` Diffusion Policy | libero-plus | - | 79.5 success rate (%) | p.9

### trained_on (4)

- `openvla-oft--generalized-training-dataset--fine-tuning` 
- `openvla-oft--libero-plus-training-dataset--fine-tuning` 
- `openvla-oft-w--libero--fine-tuning` 
- `worldvla--libero--fine-tuning` 

## Contested rows added: both sources

(none)

## Pages of the kDB that changed (git)

```
 kdb/annotated/2510.13626.pdf | 12847 +++++++++++++++++++++++++++--------------
 1 file changed, 8548 insertions(+), 4299 deletions(-)
```
