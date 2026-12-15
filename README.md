<div align="center">

<img width="100%" src="./assets/MD_Saifullah_Sharafat.svg" alt="Pipeline from field IoT sensors and edge devices to computer vision, calibration and decisions" />
<h1>MD Shaifullah Sharafat</h1>
<p><b>Machine Learning Researcher · Trustworthy Computer Vision · Sensor-based AI for Agriculture</b></p>
<img width="700" src="https://readme-typing-svg.demolab.com?font=Fira+Code&amp;size=18&amp;duration=3300&amp;pause=1400&amp;color=22D3EE&amp;center=true&amp;vCenter=true&amp;width=700&amp;lines=Robust+vision+under+shortcuts+and+domain+shift;Learning+from+incomplete+labels+in+field+imagery;Edge+AI%3A+from+sensor+signals+to+decisions" alt="Robust vision, incomplete labels, edge AI" />

[![Google Scholar](./assets/scholar-badge.svg)](https://scholar.google.com/citations?user=Y1GviSYAAAAJ&hl=en)
[![ResearchGate](https://img.shields.io/badge/ResearchGate-Profile-0D1117?style=for-the-badge&logo=researchgate&logoColor=00CCBB)](https://www.researchgate.net/profile/Md-Sharafat-2)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0005--7757--6950-0D1117?style=for-the-badge&logo=orcid&logoColor=white)](https://orcid.org/0009-0005-7757-6950)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0D1117?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/shaifullah-sharafat/)
[![Email](https://img.shields.io/badge/Email-Contact-0D1117?style=for-the-badge&logo=gmail&logoColor=white)](mailto:shaifullah.sharafat@northsouth.edu)

<img width="100%" src="./assets/telemetry.svg" alt="80 citations, 2 journal papers, 1 under review, h-index 2" />

<p><a href="#research-profile">About</a> &nbsp;/&nbsp; <a href="#publications">Papers</a> &nbsp;/&nbsp; <a href="#research-in-progress">Research</a> &nbsp;/&nbsp; <a href="#experience">Experience</a> &nbsp;/&nbsp; <a href="#toolkit">Toolkit</a></p>

</div>

## Research profile

I am a **Computer Science and Engineering graduate of North South University** (B.Sc., 2020-2025) working on **robust and trustworthy computer vision and sensor-based AI for agriculture**. My work spans an IoT crop-recommendation system on a Raspberry Pi, self-supervised and transformer-based plant disease recognition, and learning from incomplete labels in field imagery, with a steady focus on **shortcut learning, calibration and domain shift**.

> **Where I'm heading:** high-throughput phenotyping and trustworthy AI for climate-resilient grain production.

**Interests:** Trustworthy & Responsible AI · Computer Vision · High-Throughput Phenotyping · Precision Agriculture · Robustness & Domain Shift · Learning with Incomplete Labels · Self-Supervised Learning · Multimodal Sensing · Edge AI

## Publications

<table>
<tr>
<td width="50%" valign="top">
<h3>🌾 Edge intelligence for precision agriculture</h3>
<p><strong>An IoT-enabled AI system for real-time crop prediction using soil and weather data in precision agriculture</strong></p>
<p><em>Smart Agricultural Technology, 12, 101263, 2025</em> · <strong>First author</strong> · <strong>75 citations</strong></p>
<ul><li>Soil N-P-K, pH, moisture and live weather fused for crop recommendation</li><li>Raspberry Pi acquisition, inference, telemetry and cloud monitoring</li><li>Classical ensembles and deep tabular architectures</li></ul>
<a href="https://doi.org/10.1016/j.atech.2025.101263"><strong>Paper</strong></a> · <a href="https://github.com/SAIFULLAH-SHARAFAT/An-IoT-Enabled-AI-System-for-Real-Time-Crop-Prediction-Using-Soil-and-Weather-Data"><strong>Code</strong></a>
</td>
<td width="50%" valign="top">
<h3>🌿 Self-supervised vision for plant health</h3>
<p><strong>Towards practical AI for agriculture: A self-supervised attention framework for Spinach leaf disease detection</strong></p>
<p><em>PLOS ONE, 21(1), e0340989, 2026</em> · <strong>Second author</strong></p>
<ul><li>SimSiam pretraining with attention-enhanced CNNs</li><li>CNN and ViT benchmarking under limited data</li><li>Calibration, corruption robustness, Grad-CAM explainability</li><li>Best model: <strong>97.31% accuracy</strong>, <strong>0.9983 macro ROC-AUC</strong></li></ul>
<a href="https://doi.org/10.1371/journal.pone.0340989"><strong>Paper</strong></a> · <a href="https://github.com/SAIFULLAH-SHARAFAT/A-Self-Supervised-Deep-Learning-Framework-for-Malabar-Spinach-Leaf-Disease-Classification"><strong>Code</strong></a> · <a href="https://huggingface.co/datasets/saifullah03/malabar_spinach_leaf_disease_dataset"><strong>Dataset</strong></a>
</td>
</tr>
</table>

**Under review (first author):** *Color-Aware and Token-Attentive Swin Transformers for Tea Leaf Disease and Pest Classification.* RGB-HSV fusion, residual scalar/vector gating, EMA training and token-level attention, evaluated with multi-seed Macro-F1, bootstrap reliability, controlled color/noise/shadow perturbations and multi-CAM consensus explainability. The strongest model runs in a server-assisted mobile prototype.

## Research in progress

<table>
<tr>
<td width="55%" valign="top">
<h3>🧪 Selection-aware learning from structured omissions</h3>
<p><strong>Instance segmentation · 2026-present · in preparation</strong></p>
<ul>
<li>Dataset audit: capture session almost determines species (Cramér's V = 0.98; linear probe on background pixels reaches 0.73 balanced accuracy vs. 0.25 chance)</li>
<li>Omission unit as an experimental variable: identity-group omission leaves <b>79.6-82.0%</b> of weed groups unlabeled vs. 37.3-41.1% at matched label counts</li>
<li>Selection-aware unmatched-query likelihood for DETR-style detectors: <b>+1.77 mask AP</b> over an audit-label control (five paired seeds, 90% t-interval [+1.32, +2.22])</li>
<li>Expert re-annotation: 0% of small plants exactly labeled vs. 76.9% of large plants</li>
</ul>
<sub>Honest scope: no separation from the binary marginal-background baseline; lower than standard training on real weed labels; a pre-specified 30-run replication is pending.</sub>
</td>
<td width="45%" valign="top">
<h3>🧠 Multicenter 3D DaT-SPECT classification</h3>
<p><strong>DrivenData challenge · 2026</strong></p>
<ul>
<li>3D/2.5D pipeline with acquisition-group-held-out validation, calibration, domain-shift stress tests and ablations</li>
<li>Out-of-fold log loss <b>0.290</b>, AUROC <b>0.946</b></li>
<li>Public leaderboard log loss 0.313, AUROC 0.930</li>
</ul>
<a href="https://github.com/SAIFULLAH-SHARAFAT/DaT-Parkinson-Challenger"><strong>Repository →</strong></a>
<h3>🗣️ Social-bias drift across Bangla forms</h3>
<p>A controlled benchmark of LLM bias across Bangla script, Romanized Bangla and Banglish.</p>
</td>
</tr>
</table>

## Experience

| Period | Role | Focus |
|---|---|---|
| **2026-Present** | **Independent Researcher** | Selection-aware segmentation, 3D medical imaging, Bangla bias benchmark |
| **Apr-Jun 2025** | **IoT Engineer**, Neways International Company Ltd | ESP32, Raspberry Pi, FreeRTOS, real-time telemetry, firmware and deployment debugging |
| **2024-2025** | **Capstone Research Lead**, North South University & Habiganj Agricultural University | End-to-end IoT-AI crop system, from problem formulation to first-author publication |
| **2024-2025** | **Research Assistant**, Habiganj Agricultural University (Dr. Mohammad Aminul Islam) | AI/ML and IoT support, sensor data collection, preparation and analysis |

**Education:** B.Sc. in CSE, North South University, 2020-2025 ·

## Toolkit

<div align="center">

<img width="100%" src="./assets/toolkit.svg" alt="Toolkit in four lanes: learn, evaluate, build, deploy" />

<sub><i>Tap a lane below to see where each tool is used.</i></sub>

</div>

<details>
<summary><b>Learn</b> · PyTorch · TensorFlow · scikit-learn · Swin / ViT · DETR</summary>

- **Self-supervised pretraining (SimSiam)** with attention-enhanced CNNs for Spinach leaf disease detection (PLOS ONE).
- **Color-aware Swin Transformers** with RGB-HSV fusion, gating, EMA training and token attention for tea leaf disease and pest classification.
- **DETR-style detectors and instance segmentation** with a selection-aware unmatched-query likelihood for structured label omissions.
- **Classical ensembles and tabular deep models** for crop recommendation from soil and weather data.

</details>

<details>
<summary><b>Evaluate</b> · Calibration · Robustness · Shortcut tests · Bootstrap CIs · Ablations</summary>

- **Shortcut audits:** capture session almost determines species in a weed dataset (Cramér's V = 0.98).
- **Paired-seed and bootstrap evaluation** with pre-specified effect sizes and sealed test splits.
- **Corruption robustness** with controlled color, noise and shadow perturbations, plus consensus explainability across multiple CAM methods.
- **Calibration and domain-shift stress tests** with acquisition-group-held-out validation on 3D DaT-SPECT data.

</details>

<details>
<summary><b>Build</b> · Python · SQL · Bash · Git · LaTeX</summary>

- **Python** (primary) with NumPy and pandas for pipelines, experiments and analysis; **SQL** for data work.
- **Bash, Linux and Git/GitHub** for reproducible runs and version control; **LaTeX** for papers.
- C/C++ and MATLAB at working familiarity.

</details>

<details>
<summary><b>Deploy</b> · Raspberry Pi · ESP32 · Arduino · FreeRTOS · Edge inference</summary>

- **Raspberry Pi** sensing and edge-computing stack: acquisition, preprocessing, model inference, telemetry and cloud monitoring (Smart Agricultural Technology).
- **ESP32, FreeRTOS and sensor buses** (UART, I2C, SPI) for embedded sensing and real-time telemetry at Neways International.
- **Arduino** and environmental sensors for soil NPK, pH, moisture, temperature and humidity.

</details>

## Training

**Deep Learning Specialization**, DeepLearning.AI (2026) · **Introduction to Programming the IoT**, UC Irvine (2026) · **Mathematics for ML & Data Science**, DeepLearning.AI (2025) · **Supervised ML**, Stanford (2024)

<details>
<summary><b>Selected credentials</b></summary>

<br>

**Deep learning and machine learning**

- [Neural Networks and Deep Learning](https://www.coursera.org/account/accomplishments/certificate/C7E8LSWH13YS) — DeepLearning.AI, 2026
- [Improving Deep Neural Networks: Hyperparameter Tuning, Regularization and Optimization](https://www.coursera.org/account/accomplishments/certificate/5D40TJ7I73WG) — DeepLearning.AI, 2026
- [Structuring Machine Learning Projects](https://www.coursera.org/account/accomplishments/certificate/1CMAOV3PMIAQ) — DeepLearning.AI, 2026
- [Convolutional Neural Networks](https://www.coursera.org/account/accomplishments/certificate/4R2QGVV3GW6A) — DeepLearning.AI, 2026
- [Mathematics for Machine Learning and Data Science](https://www.coursera.org/account/accomplishments/certificate/5RXMSBZKD1DI) — DeepLearning.AI, 2025
- [Supervised Machine Learning: Regression and Classification](https://www.coursera.org/account/accomplishments/certificate/KNS9GQDXE2TB) — Stanford Online, 2024

**Programming and data**

- [Python for Everybody](https://www.coursera.org/account/accomplishments/certificate/87TWKN4V08NN) — University of Michigan, 2026
- [SQL for Data Science](https://www.coursera.org/account/accomplishments/certificate/BQRM5124D3B8) — University of California, Davis, 2026
- [Python for Data Science, AI & Development](https://www.coursera.org/account/accomplishments/certificate/APYU7GMUJDTG) — IBM, 2024
- [HackerRank Python Certificate](https://www.hackerrank.com/certificates/3bcbdadf4f85) — HackerRank, 2025

**IoT and embedded systems**

- [The Raspberry Pi Platform and Python Programming for the Raspberry Pi](https://www.coursera.org/account/accomplishments/certificate/4TCNEF81CCMM) — University of California, Irvine, 2025
- [The Arduino Platform and C Programming](https://www.coursera.org/account/accomplishments/certificate/DMXZOZRTD5VZ) — University of California, Irvine, 2025
- [Interfacing with the Arduino](https://www.coursera.org/account/accomplishments/certificate/U0XNDAYUQ1NM) — University of California, Irvine, 2025
- [Introduction to the Internet of Things and Embedded Systems](https://www.coursera.org/account/accomplishments/certificate/JKYKJFNCL73S) — University of California, Irvine, 2025
- [Getting Started with Azure IoT Hub](https://www.coursera.org/account/accomplishments/certificate/37M4BPYRRQHD) — Coursera Project Network, 2024

**Research and communication**

- IEEE Authorship and Open Access Symposium — IEEE, 2025
- [Academic English: Writing](https://www.coursera.org/account/accomplishments/certificate/XV2AX1BOZZ68) — University of California, Irvine, 2025
- [Speak English Professionally](https://www.coursera.org/account/accomplishments/certificate/W5RF00NSYA5T) — Georgia Institute of Technology, 2025

</details>

## GitHub activity

<div align="center">

<img width="100%" src="./assets/activity.svg" alt="3D contribution skyline with streak statistics" />

<img width="100%" src="https://raw.githubusercontent.com/SAIFULLAH-SHARAFAT/SAIFULLAH-SHARAFAT/output/github-snake-dark.svg" alt="Contribution snake animation" />

</div>

## Let's connect

I welcome collaboration on **trustworthy computer vision, phenotyping, learning with incomplete labels, and edge AI for agriculture**.

<div align="center">

[**Google Scholar**](https://scholar.google.com/citations?user=Y1GviSYAAAAJ&hl=en) · [**ResearchGate**](https://www.researchgate.net/profile/Md-Sharafat-2) · [**ORCID**](https://orcid.org/0009-0005-7757-6950) · [**LinkedIn**](https://www.linkedin.com/in/shaifullah-sharafat/) · [**Email**](mailto:shaifullah.sharafat@northsouth.edu)

![Footer](https://capsule-render.vercel.app/api?type=waving&height=105&section=footer&color=0:0D1117,50:164E63,100:7C3AED)

</div>
