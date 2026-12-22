---
title: "D-score-এর বাইরে: অন্তর্নিহিত সামাজিক জ্ঞান পরিমাপে বহুস্তরীয় স্টোকাস্টিক পরিসংখ্যান মডেল"
summary: "একজন পরিসংখ্যানবিদ কীভাবে IAT-এর trial-level data, hierarchical models, reliability, stochastic process এবং experimental design ব্যবহার করে গবেষণাটি সমৃদ্ধ করতে পারেন।"
date: 2026-12-21
category: science
---

**গবেষণা প্রস্তাব (Research proposal)** — এটি সম্পন্ন গবেষণা বা নতুন empirical result নয়; একটি পরিসংখ্যানভিত্তিক methodological roadmap। [প্রথম নিবন্ধে](hidden-biases-of-the-human-mind.html) আমরা মাহজারিন বানাজির implicit social cognition গবেষণার সাধারণ ধারণা বুঝেছি। এবার প্রশ্ন হলো, একটি cognitive process-এর পরিমাপকে কীভাবে আরও বিশ্বাসযোগ্য করা যায়?

## ১. একটি স্কোরের ভেতরে কী আছে?

IAT-এর প্রচলিত D-score দুই ধরনের pairing-এর reaction time-এর standardized difference।[^1] যেমন, দুটি গড়ের পার্থক্য 150 ms, illustrative pooled standard deviation 250 ms হলে সরল অনুপাত <span class="ebr-math" data-ebr-math="\frac{150}{250}=0.60">150/250 = 0.60</span>। প্রকৃত scoring algorithm-এ নির্দিষ্ট block pair, error penalty ও অন্যান্য নিয়ম আছে।

একজনের আজকের 0.60 কি তাঁর স্থায়ী বৈশিষ্ট্য? কাল ঘুম কম হলে বা পরীক্ষার device বদলালে কী হবে?

<figure class="editorial-visual ev-science" data-editorial-visual="measurement-model"><div class="ev-title">একটি স্কোরের পেছনে কী আছে?</div><div class="ev-pair"><div class="ev-cell"><strong>স্থায়ী প্রবণতা</strong><span class="ebr-math" data-ebr-math="\theta_i">θᵢ</span></div><div class="ev-cell"><strong>সাময়িক অবস্থা</strong><span class="ebr-math" data-ebr-math="S_{it}">Sᵢₜ</span></div><div class="ev-cell"><strong>পরিমাপের ত্রুটি</strong><span class="ebr-math" data-ebr-math="\varepsilon_{it}">εᵢₜ</span></div><div class="ev-cell"><strong>সামগ্রিক গড়</strong><span class="ebr-math" data-ebr-math="\mu">μ</span></div></div><div class="ev-join" aria-hidden="true">↓</div><div class="ev-equation"><span class="ebr-math ebr-math-display" data-ebr-math="Y_{it}=\mu+\theta_i+S_{it}+\varepsilon_{it}" data-ebr-display="true" tabindex="0">Yᵢₜ = μ + θᵢ + Sᵢₜ + εᵢₜ</span></div><figcaption>প্রস্তাবিত additive state–trait model। পুনরাবৃত্ত পরিমাপ ও শনাক্তকরণযোগ্য মডেল ছাড়া উপাদানগুলো স্বতন্ত্রভাবে অনুমান করা যায় না।</figcaption></figure>

এই proposed state–trait model-এ θᵢ দীর্ঘস্থায়ী individual tendency, Sᵢₜ occasion-specific পরিবর্তন এবং εᵢₜ measurement noise। বারবার পরীক্ষা ও যথাযথ statistical assumptions ছাড়া এদের আলাদা করা যায় না।[^2]

## ২. গড় বাদ দিয়ে সম্পূর্ণ distribution নিয়ে কাজ

Reaction time সাধারণত positive এবং right-skewed; কয়েকটি খুব ধীর response গড়কে প্রভাবিত করতে পারে।

<figure class="editorial-visual ev-science" data-editorial-visual="distribution"><div class="ev-title">Reaction time কেন গড়কে বিভ্রান্ত করতে পারে?</div><svg viewBox="0 0 410 210" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="ডানদিকে বক্র কাল্পনিক লগনরমাল ঘনত্ব; মধ্যক 500 ms, গড় প্রায় 561 ms"><path d="M45.0 145.0 L48.7 145.0 L52.3 145.0 L56.0 145.0 L59.7 144.6 L63.3 143.4 L67.0 140.6 L70.7 135.7 L74.3 128.7 L78.0 119.8 L81.7 109.7 L85.3 99.0 L89.0 88.5 L92.7 78.6 L96.3 69.8 L100.0 62.4 L103.7 56.4 L107.3 52.0 L111.0 49.0 L114.7 47.4 L118.3 47.0 L122.0 47.7 L125.7 49.2 L129.3 51.5 L133.0 54.3 L136.7 57.7 L140.3 61.3 L144.0 65.2 L147.7 69.2 L151.3 73.2 L155.0 77.3 L158.7 81.3 L162.3 85.2 L166.0 89.0 L169.7 92.7 L173.3 96.2 L177.0 99.5 L180.7 102.7 L184.3 105.7 L188.0 108.5 L191.7 111.2 L195.3 113.7 L199.0 116.0 L202.7 118.2 L206.3 120.2 L210.0 122.1 L213.7 123.8 L217.3 125.4 L221.0 126.9 L224.7 128.3 L228.3 129.6 L232.0 130.8 L235.7 131.9 L239.3 132.9 L243.0 133.8 L246.7 134.7 L250.3 135.5 L254.0 136.2 L257.7 136.9 L261.3 137.5 L265.0 138.1 L268.7 138.6 L272.3 139.1 L276.0 139.6 L279.7 140.0 L283.3 140.4 L287.0 140.7 L290.7 141.0 L294.3 141.3 L298.0 141.6 L301.7 141.9 L305.3 142.1 L309.0 142.3 L312.7 142.5 L316.3 142.7 L320.0 142.9 L323.7 143.0 L327.3 143.2 L331.0 143.3 L334.7 143.4 L338.3 143.6 L342.0 143.7 L345.7 143.8 L349.3 143.8 L353.0 143.9 L356.7 144.0 L360.3 144.1 L364.0 144.1 L367.7 144.2 L371.3 144.3 L375.0 144.3 L375 145 L45 145 Z" fill="#D2E5DC"/><path d="M45.0 145.0 L48.7 145.0 L52.3 145.0 L56.0 145.0 L59.7 144.6 L63.3 143.4 L67.0 140.6 L70.7 135.7 L74.3 128.7 L78.0 119.8 L81.7 109.7 L85.3 99.0 L89.0 88.5 L92.7 78.6 L96.3 69.8 L100.0 62.4 L103.7 56.4 L107.3 52.0 L111.0 49.0 L114.7 47.4 L118.3 47.0 L122.0 47.7 L125.7 49.2 L129.3 51.5 L133.0 54.3 L136.7 57.7 L140.3 61.3 L144.0 65.2 L147.7 69.2 L151.3 73.2 L155.0 77.3 L158.7 81.3 L162.3 85.2 L166.0 89.0 L169.7 92.7 L173.3 96.2 L177.0 99.5 L180.7 102.7 L184.3 105.7 L188.0 108.5 L191.7 111.2 L195.3 113.7 L199.0 116.0 L202.7 118.2 L206.3 120.2 L210.0 122.1 L213.7 123.8 L217.3 125.4 L221.0 126.9 L224.7 128.3 L228.3 129.6 L232.0 130.8 L235.7 131.9 L239.3 132.9 L243.0 133.8 L246.7 134.7 L250.3 135.5 L254.0 136.2 L257.7 136.9 L261.3 137.5 L265.0 138.1 L268.7 138.6 L272.3 139.1 L276.0 139.6 L279.7 140.0 L283.3 140.4 L287.0 140.7 L290.7 141.0 L294.3 141.3 L298.0 141.6 L301.7 141.9 L305.3 142.1 L309.0 142.3 L312.7 142.5 L316.3 142.7 L320.0 142.9 L323.7 143.0 L327.3 143.2 L331.0 143.3 L334.7 143.4 L338.3 143.6 L342.0 143.7 L345.7 143.8 L349.3 143.8 L353.0 143.9 L356.7 144.0 L360.3 144.1 L364.0 144.1 L367.7 144.2 L371.3 144.3 L375.0 144.3" fill="none" stroke="#315F50" stroke-width="2.7"/><line x1="45" y1="145" x2="375" y2="145" stroke="#687D74"/><line x1="136.66666666666669" x2="136.66666666666669" y1="145" y2="33" stroke="#315F50" stroke-width="2" stroke-dasharray="4 4"/><line x1="147.8589681806882" x2="147.8589681806882" y1="145" y2="33" stroke="#96662B" stroke-width="2" stroke-dasharray="3 4"/><line x1="45" x2="45" y1="145" y2="153" stroke="#687D74"/><text x="45" y="173" font-size="16" text-anchor="middle" fill="#22352f">0</text><line x1="155" x2="155" y1="145" y2="153" stroke="#687D74"/><text x="155" y="173" font-size="16" text-anchor="middle" fill="#22352f">600</text><line x1="265" x2="265" y1="145" y2="153" stroke="#687D74"/><text x="265" y="173" font-size="16" text-anchor="middle" fill="#22352f">1200</text><line x1="375" x2="375" y1="145" y2="153" stroke="#687D74"/><text x="375" y="173" font-size="16" text-anchor="middle" fill="#22352f">1800</text><text x="210" y="199" text-anchor="middle" font-size="16" fill="#22352f">প্রতিক্রিয়ার সময় (ms)</text></svg><div class="ev-legend"><span><i style="background:#315F50"></i>মধ্যক = 500 ms</span><span><i style="background:#96662B"></i>গড় ≈ 561 ms</span></div><figcaption>তাত্ত্বিক log-normal density; μ = log(500), σ = 0.48। পর্যবেক্ষিত গবেষণা-উপাত্ত নয়।</figcaption></figure>

একটি trial-level hierarchical model-এ log(RT) outcome, pairing condition, block/order, device ও practice fixed effects; participant এবং stimulus random effects, প্রয়োজনে random pairing slope। Lognormal, shifted lognormal ও robust alternatives তুলনা করা যেতে পারে। ভুল উত্তর বাদ দিয়ে selection bias তৈরির ঝুঁকি এড়াতে error outcome-ও model করতে হবে।

## ৩. Stochastic decision process: Drift-Diffusion Model

কেউ উত্তর দেওয়ার আগে সময়ের সঙ্গে evidence জমা করে—এ ধারণাকে stochastic process দিয়ে model করা যায়। Brownian noise-সহ একটি সরল রূপ: <span class="ebr-math" data-ebr-math="\mathrm{d}X=v\,\mathrm{d}t+\sigma\,\mathrm{d}W">dX = v dt + σ dW</span>। X কোনো boundary অতিক্রম করলে সিদ্ধান্ত হয়।

<figure class="editorial-visual ev-science" data-editorial-visual="stochastic-process"><div class="ev-title">সিদ্ধান্ত নেওয়ার stochastic পথ</div><svg viewBox="0 0 420 244" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="তিনটি কাল্পনিক পথ; দুটি ওপরের সীমায় ও একটি নিচের সীমায় পৌঁছায়"><rect x="42" y="36" width="352" height="150" fill="#e1ece6"/><line x1="42" y1="36" x2="394" y2="36" stroke="#376B57" stroke-width="2" stroke-dasharray="6 4"/><line x1="42" y1="186" x2="394" y2="186" stroke="#9B6642" stroke-width="2" stroke-dasharray="6 4"/><line x1="42" y1="111" x2="394" y2="111" stroke="#8c9c95" stroke-dasharray="3 4"/><path d="M42 111 L56 126 L72 100 L89 108 L105 79 L121 88 L140 56 L155 64 L175 36" fill="none" stroke="#316753" stroke-width="3"/><path d="M42 111 L58 100 L76 116 L94 130 L112 108 L130 122 L148 105 L166 117 L184 90 L208 106 L229 78 L252 96 L275 57 L292 66 L315 36" fill="none" stroke="#3F6C9E" stroke-width="3"/><path d="M42 111 L62 135 L80 119 L104 151 L126 139 L151 170 L174 159 L198 186" fill="none" stroke="#9B6642" stroke-width="3"/><text x="393" y="25" text-anchor="end" font-size="16" fill="#22352f">উত্তর A</text><text x="393" y="208" text-anchor="end" font-size="16" fill="#22352f">উত্তর B</text><text x="220" y="235" text-anchor="middle" font-size="16" fill="#22352f">সিদ্ধান্তের সময় →</text></svg><figcaption>তিনটি schematic trajectory, simulation output নয়। সীমায় প্রথম পৌঁছালে সিদ্ধান্ত হয়। উল্লম্ব অক্ষ: সঞ্চিত evidence; অনুভূমিক অক্ষ: সময়। Klauer et al. (2007)-এর diffusion-model ধারণার শিক্ষামূলক চিত্র।</figcaption></figure>

- Drift rate (v): evidence জমার গতি।
- Boundary separation: সিদ্ধান্তের সতর্কতা।
- Non-decision time: stimulus বোঝা ও motor response-এর সময়।

একই mean reaction time ভিন্ন cognitive mechanism থেকে আসতে পারে। IAT-এ diffusion modeling আগেই ব্যবহৃত হয়েছে;[^3] তাই নতুনত্ব হবে hierarchical estimation, repeated-measures uncertainty, model comparison ও cross-cultural validation-এ, শুধু DDM চালু করায় নয়। Drift বা starting point সরাসরি নৈতিক পক্ষপাতের পরিমাপ বলে ধরে নেওয়া যাবে না।

## ৪. Reliability ও uncertainty

একটি IAT measure-এর test–retest reliability প্রায় 0.50-এর মতো হতে পারে; নির্দিষ্ট test ও sample অনুযায়ী মান বদলায়।[^2] Spearman–Brown formula-তে parallel measurements এবং uncorrelated errors ধরা হলে পুনরায় মাপা reliability বাড়াতে পারে।

<figure class="editorial-visual ev-science" data-editorial-visual="interactive-chart"><div class="ev-title">পুনরাবৃত্ত পরিমাপে reliability</div><div data-ev-calculator="reliability"><div class="ev-controls" hidden><label>প্রাথমিক reliability <output data-ev-r-out>0.50</output><input data-ev-r type="range" min="0.10" max="0.90" step="0.05" value="0.50"></label><label>পরীক্ষার সংখ্যা <output data-ev-k-out>3</output><input data-ev-k type="range" min="1" max="10" step="1" value="3"></label></div><div class="ev-equation"><span class="ebr-math ebr-math-display" data-ebr-math="\rho_k=\frac{k\rho}{1+(k-1)\rho}" data-ebr-display="true" tabindex="0">ρₖ = kρ / [1 + (k−1)ρ]</span></div><div class="ev-barrow"><div class="ev-label"><span>একটি পরীক্ষা</span><strong data-ev-before>0.50</strong></div><div class="ev-track"><div class="ev-bar" data-ev-bar-before style="width:50%"></div></div></div><div class="ev-barrow"><div class="ev-label"><span>একাধিক পরীক্ষার গড়</span><strong data-ev-after aria-live="polite">0.75</strong></div><div class="ev-track"><div class="ev-bar ev-bar-alt" data-ev-bar-after style="width:75%"></div></div></div></div><figcaption>Spearman–Brown মডেল: প্রাথমিক reliability 0.50 হলে তিনটি সমমানের পরিমাপের তাত্ত্বিক reliability 0.75। সমমান ও অসহসম্পর্কিত error ধরে; practice effect বা correlated error থাকলে ফল ভিন্ন।</figcaption></figure>

Slider সরিয়ে দেখুন, repeated test-এর সংখ্যা বা hypothetical initial reliability বদলালে ফল কীভাবে বদলায়। বাস্তব গবেষণায় practice ও correlated errors থাকলে formula যথেষ্ট নয়। Latent variable model, variance components ও uncertainty interval বিবেচনা করতে হবে।[^4]

## ৫. একজন মানুষকে সমাজ থেকে আলাদা না করে দেখা

একই ব্যক্তির association পরিবেশভেদে বদলাতে পারে। Social context-এর ভূমিকা নিয়ে bias-of-crowds framework এই প্রশ্ন তুলে ধরে।[^5] শিক্ষার্থী, প্রতিষ্ঠান এবং repeated sessions নিয়ে hierarchical sampling design সেই জটিলতা ধরতে পারে।

<figure class="editorial-visual ev-science" data-editorial-visual="study-design"><div class="ev-title">Multilevel কাঠামো</div><div class="ev-center"><div class="ev-cell"><strong>সামাজিক পরিবেশ</strong><span>অঞ্চল ও প্রতিষ্ঠান</span></div></div><div class="ev-join" aria-hidden="true">↓</div><div class="ev-three"><div class="ev-cell"><strong>প্রতিষ্ঠান A</strong><span>শিক্ষার্থী → একাধিক session</span></div><div class="ev-cell"><strong>প্রতিষ্ঠান B</strong><span>শিক্ষার্থী → একাধিক session</span></div><div class="ev-cell"><strong>প্রতিষ্ঠান C</strong><span>শিক্ষার্থী → একাধিক session</span></div></div><figcaption>প্রস্তাবিত multilevel গবেষণা নকশা; একই শিক্ষার্থীর বারবার পর্যবেক্ষণ প্রতিষ্ঠানের মধ্যে nested। বাস্তব নমুনা নয়।</figcaption></figure>

বাংলাদেশে শহর-গ্রাম, পেশা, ভাষা, শিক্ষাপ্রতিষ্ঠান ও প্রাসঙ্গিক সামাজিক অবস্থার পার্থক্য ধরে sampling frame তৈরি করা যায়। ভাষাগত stimulus familiarity, construct validity এবং measurement invariance পরীক্ষা না করে group differences-কে পক্ষপাতের পার্থক্য বলা যাবে না। প্রতিনিধিত্বের দাবি করলে probability sampling ও appropriate survey weights দরকার।

## ৬. Association আর causation এক নয়

IAT এবং behavior-এর গড় association ছোট;[^6] test পরিবর্তনের intervention বাস্তব আচরণ বদলাবে এমন নিশ্চয়তা নেই।[^7] তাই independent randomized experiment দরকার।

<figure class="editorial-visual ev-science" data-editorial-visual="randomized-design"><div class="ev-title">Randomized Vignette Experiment</div><div class="ev-center"><div class="ev-cell"><strong>অংশগ্রহণকারীদের random assignment</strong><span>একই যোগ্যতা ও অভিজ্ঞতার প্রোফাইল</span></div></div><div class="ev-join" aria-hidden="true">↓</div><div class="ev-pair"><div class="ev-cell"><strong>Group A</strong><span>পুরুষ-সংকেত</span></div><div class="ev-cell"><strong>Group B</strong><span>নারী-সংকেত</span></div></div><div class="ev-join" aria-hidden="true">↓</div><div class="ev-center"><div class="ev-cell"><strong>একই outcome মাপা</strong><span>যোগ্যতার রেটিং · interview সুপারিশ · প্রস্তাবিত বেতন</span></div></div><figcaption>গবেষণার প্রস্তাব; profile cue-এর causal effect পরীক্ষা করে, IAT স্কোরের causal effect নয়।</figcaption></figure>

সমমানের কাল্পনিক আবেদনপত্রে randomly assigned gender cue দিয়ে মূল্যায়নের পার্থক্য দেখা যেতে পারে। এতে ওই cue-এর causal effect নির্ণয়ের সুযোগ হয়। আলাদা IAT measure-এর সঙ্গে effect modification বিশ্লেষণ করা যায়, তবে measurement error বিবেচনা করে। IAT score নিজে আচরণের causal driver—এ সিদ্ধান্ত পরীক্ষাটি একা প্রমাণ করে না।

## ৭. বাস্তবায়নের পরিকল্পনা

| ধাপ | কী করব | কী দিয়ে বিচার করব |
|---|---|---|
| ১. Data audit | ওপেন trial-level data-তে scoring পুনরুৎপাদন | D-score agreement, missingness, errors |
| ২. Model benchmark | D-score, mixed model, hierarchical DDM | bias, RMSE, interval coverage, calibration |
| ৩. Simulation | জানা parameter দিয়ে data generate | parameter recovery, identifiability |
| ৪. Validation | held-out participant ও আলাদা sample | out-of-sample performance, group invariance |
| ৫. Pilot experiment | repeated IAT ও randomized vignette | reliability, cue effect, behavioral validity |

প্রথমে Project Implicit-এর ওপেন ডেটা[^8] audit করা বাস্তবসম্মত; তবে repeated ID, trial-level availability, consent ও sampling যাচাই করেই নির্দিষ্ট dataset নির্বাচন করতে হবে। Pilot preregister করে sample size simulation করা যায়; reporting-এ anonymization ও research ethics অপরিহার্য।

**মূল কথা:** পরিসংখ্যানবিদের অবদান শুধু জটিল model বানানো নয়। একটি score কী মাপে, কতটা অনিশ্চিত, কীভাবে যাচাইযোগ্য এবং কোথায় প্রয়োগ করা উচিত নয়—এসব স্পষ্ট করা। এই পথে গবেষণা মনোবিজ্ঞানকে সমৃদ্ধ করবে, ভুল ব্যক্তিগত সিদ্ধান্তের ঝুঁকিও কমাবে।

## তথ্যসূত্র

[^1]: Greenwald, Nosek & Banaji (2003), [Understanding and using the Implicit Association Test: I. An improved scoring algorithm](https://doi.org/10.1037/0022-3514.85.2.197).
[^2]: Greenwald et al. (2022), [Best research practices for using the Implicit Association Test](https://doi.org/10.3758/s13428-021-01624-3).
[^3]: Klauer et al. (2007), [Understanding the role of cognitive processes in the Implicit Association Test](https://doi.org/10.1037/0022-3514.93.3.353).
[^4]: Carpenter et al. (2023), [Repeated measurement and IAT research](https://doi.org/10.1177/01461672221099372).
[^5]: Payne and colleagues, [The bias of crowds: Rethinking implicit bias in social context](https://www.cambridge.org/core/books/abs/cambridge-handbook-of-implicit-bias-and-racism/bias-of-crowds-rethinking-implicit-bias-in-social-context/AF65FEFB8116C3DEE4D08FD9E92A208E).
[^6]: Kurdi et al. (2019), [Relationship between the IAT and intergroup behavior: A meta-analysis](https://doi.org/10.1037/amp0000364).
[^7]: Forscher et al. (2019), [A meta-analysis of procedures to change implicit measures](https://doi.org/10.1037/pspa0000160).
[^8]: Project Implicit data resources, [raw data](https://osf.io/y9hiq/), [processed data](https://osf.io/qywh4/).
