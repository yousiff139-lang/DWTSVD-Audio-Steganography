"""
Build the complete v41_formatted.md using the user's exact humanized text.
Sections 4.6 completion, 4.7, 5.0 are written in the same humanized voice.
"""

# Front matter must keep exact line positions for the DOCX generator
# Line 0: title, Line 2: authors, Lines 4-5: affiliations, Line 23 (0-idx): abstract

FRONT_MATTER = """A dual-mode audio steganography framework combining DWT-SVD and adaptive stereo LSB for secure high-capacity multimedia transmission

Karrar H. Ismail \u1d43\u00b7*, Haider I. Shahadi \u1d47

\u1d43 Computer Engineering Department, College of Engineering, Mustansiriyah University, 10052, Baghdad, Iraq
\u1d47 Department of Electrical and Electronic Engineering, College of Engineering, University of Kerbala, 56001, Karbala, Iraq

\\* Corresponding author.
E-mail address: en5023307@uomustansiriyah.edu.iq (K.H. Ismail).

A R T I C L E   I N F O

Keywords:
Audio steganography
Quantization index modulation
Adaptive LSB
ChaCha20
Reed-Solomon codes
Steganalysis
PEAQ

A B S T R A C T

"""

ABSTRACT = "Getting more data into audio without losing it during playback is still tough. Many current systems improve hiding space by weakening resistance to damage. Instead of boosting both, they pick just one. Methods changing raw samples fit much information yet fail when files shrink later. Techniques working in frequency zones handle noise well though move little at a time. Some mix wavelets and matrix math to survive rough conditions but carry tiny loads. Here, switching between two modes based on how much needs sending helps balance output size and survival rate. Inside the robust DWT-SVD framework, metadata slips into place via Quantization Index Modulation, shielded by a compact Reed-Solomon RS(100, 50) scheme. Because human hearing varies, a masking module - based on MPEG-1's bark scale - adjusts QIM step size block by block, tucking noise under perceptual limits. When data loads grow heavy, an energy-sensitive stereo LSB method takes over, guided by a three-level MSB-filtered plan that quiets distortion during quiet moments. To dodge detection patterns, embedding spots scatter using a full-file shuffle driven by a 256-bit ChaCha20 keystream. Tests across 70 tracks from the EBU SQAM collection (44.1 kHz, 16-bit PCM, two channels) reveal the DWT-SVD path fits 1.25 KiB with more than 65 dB of signal clarity; meanwhile, the LSB route pushes 162.3 kbps - totaling 594.3 KiB - at 94.9 dB SNR. Despite high clarity shown by advanced PEAQ metrics, subtle shifts appear across methods. A mean score of -0.05 emerges with DWT-SVD, whereas LSB yields -0.2 - both close to imperceptibility. Detection via Sample Pair Analysis, chi-square tests, or even CNN models struggles to separate embedded signals from original audio. When noise hits 15 dB AWGN, DWT-SVD still achieves flawless data retrieval. Compression trials involving MP3 and Opus reveal how tightly linked resilience is to perceptual invisibility in QIM techniques."

# Body sections - user's EXACT humanized text
BODY = r"""
1. Introduction

Communication secrecy often relies on steganography, whereas cryptography focuses on shielding what is said. Audio files serve as frequent carriers for hidden information due to their dense time-based structure and widespread movement across networks. Though, embedding messages into sound poses challenges - human hearing detects slight shifts in timing and frequency with ease [1,2]. Subtle changes in volume may reveal concealed data without warning.

Through the writings, a distinct split in approach becomes evident. Though time-based methods like LSB substitution offer large storage space, they tend to break easily. When basic lossy compression appears, or during resampling, hidden information often vanishes [2]. Instead of swapping amplitudes directly, echo hiding leans on how humans perceive timing gaps - yet still struggles with limited throughput. Signal features carry embedded information in transform-based designs. Though techniques like DWT combined with SVD endure strong processing distortions [4,5], they handle only small data volumes. Work so far has refined each method separately [6,7]; meanwhile, neural approaches begin to emerge [8]. Meeting high capacity, resilience, and invisibility at once remains difficult in sound hiding tasks.

Despite targeting just one math area, modern systems often miss broader usability. Take recent space-based prediction tools - these hit invisibility scores past 105 dB [22], yet break when compressed. On the flip side, frequency-focused approaches hold up well, although they move data too slowly. Instead of relying on standard placement, certain strategies turn to nature-inspired searches like Shark Smell Optimization [23] to find optimal hiding spots for information. Because those processes demand intense computation, applying them live - or at scale - becomes unworkable.

A fresh approach tackles existing gaps through four key elements

Split operation happens by design: heavy media flows into a flexible pixel-level handler. Instead, slim text data slips into transformed coefficients using a tailored wavelet-singular setup. Payload paths shift on their own, depending on content type.

Instead of slow, complex search methods [23], a 256-bit ChaCha20 stream cipher generates shuffled embedding positions in fixed order. Because it avoids predictable patterns, analysis based on structure becomes harder - yet speed remains high. Unrelated to randomness from heuristics, the method relies on deterministic output that still appears irregular. Even so, timing stays low thanks to efficient encryption logic built into modern processors. Permutation occurs once per session, reducing overhead without sacrificing protection level.

One way to hide data in audio shifts away from treating both channels the same. Instead of mirroring information across left and right, this approach splits their roles unevenly. While the left holds the actual hidden message, it also sets thresholds based on its most significant bit activity. On the opposite side, the right contains nothing but a scrambled version using exclusive-or masking. This separation keeps patterns between channels from revealing the presence of concealed content.

Starting with broad protection, the system counters various threats simultaneously. Under 15 dB of white noise, signal integrity holds firm - bit error rate stays at zero after decoding. Instead of combining layers directly, encryption disperses data across least significant bits, pushing deep learning classifiers toward chance-level performance. When compressed through audio codecs like MP3 or Opus, subtle shifts in watermark strength reveal a core limitation: clarity often weakens when resilience strengthens. Rather than relying on one method, design choices balance visibility and durability using refined quantization steps. At its peak, the approach thwarts distortion without obvious artifacts. Still, gains in stealth come at the cost of reduced fault tolerance under real-world conditions.

2. Related work

2.1. Time-domain steganography techniques

Started by shifting sound timing slightly, hidden data in audio took shape slowly. Early efforts mostly used least-important bit changes along with adjustments to wave phases. In their review, Bender and colleagues listed core methods like LSB tricks, altering delays, reflections for concealment, and wide-frequency signaling. Work by Djebbar's team compared many ways to hide messages inside recorded speech or music. Audio marked using broad frequency patterns got deeper attention through research led by Kirovski and Malvar. One of these three surveys pointed out how balancing capacity, robustness, and imperceptibility demands trade-offs. Because achieving peak performance across all three is impossible, a solution must shift priorities depending on need. Such reasoning underpins the approach detailed in Section 3. Though none can win everywhere, adapting behavior helps get closer.

New techniques in spatial interpolation aim for near-invisible results. While Firdaus and team introduced a model based on four elements - interpolation, layered encoding, refined sampling, plus smooth transitions - it still fails when files undergo lossy compression. Their system reached signal quality beyond 105 dB. In contrast, work by Manjunath et al. uses shark-inspired computing to guide data hiding in audio, relying on encrypted payloads and size reduction. Despite its ability to find efficient insertion points through intelligent search, processing demands are so high that live transmission becomes unfeasible.

Right now, methods working in the time domain fall short when it comes to combining strong data capacity with resistance to signal degradation. Although designed primarily to boost storage limits, the energy-aware layer assignment introduced in Section 3.4 targets just one part of the challenge - meanwhile, Section 3.2 presents a faster way to choose indexes without relying on complex optimization routines.

2.2. Frequency-domain steganography techniques

Despite weaknesses in time-based hiding techniques, frequency approaches drew increased interest. Embedded data survived better when placed into wavelet coefficients. Using SVD inside the wavelet space, researchers like Vivekananda Bhat and team introduced marks that resisted distortion. Even under pressure from MP3 conversion or added noise, signal clarity stayed intact - measurements showed levels above 20 dB in SNR. What began here defined what attacks look like in transform-domain studies today. Yet their 45.9 bps transmission speed struggles to carry current media demands. In another trial, Al-Haj and Mohammad [5] followed close behind using DWT-SVD marking - wavelets again proved tough spots to embed into. Step by step, Ozer et al. [10] adjusted the shape of DWT-SVD setups though limits on storage stayed stubbornly unchanged.

Wavelet methods handle signal distortion more effectively than spatial techniques when tested in OFDM settings, according to Hamdi and colleagues [7]. Despite harsh propagation conditions, these models maintain data integrity through coherent structure retention. In varying channel scenarios, their performance highlights benefits tied to working within the frequency domain. Such results point to a stronger resilience pattern where traditional embeddings struggle.

Even though frequency-based methods are strong, they still manage only a few kilobytes in transfer speed. Building on that reality, the system laid out in Section 3.3 works alongside it - not instead - with an extra layer running in parallel: a space-focused module built for volume.

2.3. Chaotic encryption and deep learning approaches

Surprisingly, newer research dives into encryption methods rooted in chaos theory combined with intricate network layouts. Instead of conventional approaches, Nasr and team [6] embedded pictures inside sound files using chaotic patterns tied to ISTFT techniques - achieving a signal clarity level measured at 91.2 dB PSNR. What stands out is how their design uses unpredictable key variations to block forced decoding attempts; yet processing demands tend to slow down large-scale deployment.

Complex neural models reshaped how research advances here. Starting with Baluja [8], convolutional nets proved effective at nesting images inside others. Instead of traditional methods, Volkhonskiy et al. [11] along with Hayes and Danezis [12] turned to adversarial training for crafting hidden visuals. Later, Kreuk et al. [17] shifted focus - applying similar ideas to audio, embedding data into sound without degrading quality. Yet when working with raw audio streams, modeling subtle perceptual limits demands heavy computation despite progress.

Heavy computation still limits today's deep learning steganography systems when used live. Without any neural networks, the method sidesteps that burden completely - using fixed crypto-based dispersion (Section 3.2), while guided by perceptual sound boundaries (Section 3.4.1). Though modern models demand high resources, this approach operates leaner through predictability rather than training. Efficiency emerges not from complexity, but from deliberate simplicity in design choices made early.

2.4. Steganalysis methods

Progress in steganalysis now leans heavily on machine learning rather than older techniques. Where early methods focused on basic statistical irregularities, newer approaches replaced them gradually. The chi-square test by Westfeld and Pfitzmann [13] set an early standard using frequency analysis. Instead of broad scans, SPA - introduced by Dumitrescu et al. [14] - compares adjacent values to spot hidden data patterns. Later, high-dimension models emerged when Fridrich and Kodovsky [15] built systems feeding rich features into classifiers.

Because of advances in machine learning, today's forensic tools rely on convolutional neural networks to detect tiny leftover signals within frequency bands. Introduced by Lin et al. [16], a modified version of these networks targets audio-based hidden data detection, presented at the ACM IH&MMSEC event. For any method hiding information to remain effective, it needs to withstand not only traditional statistical tests but also newer model-driven analysis using such networks.

Though hidden data often leaves detectable traces, this approach uses encrypted index distribution - detailed in Section 3.2 - to disrupt visual regularities. Instead of relying on location alone, it shifts focus to spectral modification via quantization indexing, explained in Section 3.3, which evades detection in transformed signals. Because both methods operate differently across domains, their combination weakens forensic analysis from gaining reliable evidence.

3. The proposed method

One way to look at it: two separate embedding systems handle different kinds of input without overlap. Depending on the characteristics of each payload, routing decisions shift accordingly. When bandwidth needs stay low, signals move into the DWT-SVD pathway - details appear in Section 3.3. Heavier streams, such as rich media, take another path entirely - the adaptive spatial LSB method covered in Section 3.4. Even though they work independently, both pass through the same ChaCha20-based scrambling stage beforehand (see Section 3.2). Processing time stays low: one 30-second stereo WAV file uses just 140 milliseconds on an average Intel i7-12700H chip. Though built for text, the system handles up to 1.25 KiB thanks to DWT-SVD limits. When data exceeds that size, human intervention directs it to the LSB module - no auto-switching here. Look at Figure 1 for how the sender side connects; the listener setup follows in Figure 2. Routing decisions unfold visually in Figure 3, mapping where each piece goes.

3.1. System architecture

[Fig. 1]

Diagram 1 shows the structure of the suggested two-part audio hiding system on the sending side. Instead of combining paths, the Payload Type Router sends textual data into the DWT-SVD sequence while routing multimedia into the adjustable LSB path. Although separate, both streams receive position randomization via a 256-bit ChaCha20 encryption layer. Following that stage, an XOR operation applied only to the right audio channel reduces similarity between left and right sound outputs.

[Fig. 2]

Shown in Fig. 2 is a block layout on the receiving end for pulling out and rebuilding data. From the audio file's metadata, the system retrieves a 96-bit plain-text number called N. Using PBKDF2, it then produces a secret key K from that value. With both K and N ready, ChaCha20 encryption begins its setup phase. The initial eight sound samples undergo decryption next, aiming to uncover a specific four-byte identifier. That sequence must match exactly 0xAB5A3C7D; only then does the process shift toward extracting bits using least significant positions. When mismatched, an alternate route based on discrete wavelet transforms combined with singular value decomposition takes over instead.

3.2. Cryptographic scattering layer

Because data added step by step causes tight groupings in statistics, a pattern that structural steganalysis detects easily, the method shuffles every position involved in hiding information throughout the whole audio file. This reshuffling follows rules set by the ChaCha20 stream cipher [18], applied uniformly in both processes.

Managing keys and nonces begins with the system taking the user's provided passphrase. Following that, it processes the input through PBKDF2-HMAC-SHA256. Despite its complexity, the function relies on a fixed count: six hundred thousand rounds of hashing. During this process, a randomly created 128-bit salt shapes the outcome. As a result, a 256-bit encryption key, labeled K, emerges. Separately - yet simultaneously - a new 96-bit nonce, called N, appears for each session. Unlike secret values, both salt and N live unencrypted. Their storage location? Embedded directly within the RIFF header of the WAV container. Even if someone reuses a password, safety holds - each unique salt means the generated (K, N) pair stays distinct. Because of this separation, overlapping keystreams, noted as risky in RFC 8439 [18], simply do not occur.

One ChaCha20 round using key K and nonce N produces keystream S. From that result, a clear split occurs in the byte sequence. Starting at zero, the first four bytes - S[0] through S[3] - secure the detection tag. This value matches the fixed pattern 0xAB5A3C7D. From bytes S[4:8], a number is extracted to define how much data fits in the payload. Following this, the rest of the keystream gets arranged by value, forming an order used later by both insertion methods. Instead of reusing the first sequence, a separate ChaCha20 process begins - this one uses key K and modifies nonce N by flipping its last bit. That alternate stream, named S2, only serves to hide Right channel bits through bitwise XOR inside the LSB method (see Section 3.4.2). Because the nonce changes slightly, the two outputs stay cryptographically unrelated.

Starting at step one, the process unfolds when metadata is pulled by the receiver. From there, values N and the salt emerge clearly. Using these, key K forms again through derivation. Following that, both S and S2 come back into existence algorithmically. Right after, decryption targets the header block - this happens using only the initial eight audio samples. Then comes verification: detection of the fixed pattern 0xAB5A3C7D must occur successfully. A single 4-byte identifier slashes incorrect detection chances to one in four billion. Such precision makes unintended system activation effectively unachievable.

3.3. DWT-SVD embedding pipeline

Should noise resistance matter most, sound shifts into a two-stage Haar Discrete Wavelet Transform. This breaks down the single-axis signal x[n], structured like so:

x[n] = {cA₂, cD₂, cD₁}     (1)

At level two, cA₂ stands for the approximation part while cD₂ captures finer variations. Level one details appear through cD₁ instead. These elements separate broad trends from localized shifts across scales.

Now comes the isolation of low-frequency approximation coefficients labeled cA₂. These values get split next - grouped into sequences of sixteen elements without gaps. Arranged afterward in rows, they form compact 4 by 4 grids. Each grid faces analysis through Singular Value Decomposition shortly after

A = UΣVᵀ     (2)

Among the components, A stands as a 4×4 matrix while U serves as its left singular counterpart; meanwhile, Σ appears in diagonal form holding values σ₁ through σ₄. Transposed, Vᵀ completes the structure as the right singular element's mirror image. Dominating them numerically, σ₁ - the top-ranked singular value - guides application within Quantization Index Modulation (QIM) [19].

3.3.1. Quantization index modulation

One way to handle the embedding process uses a lattice-based quantization method. When placing each bit b, the adjusted singular value gets determined through calculation. This approach ties the modification directly to the structure of the grid-like system. Instead of random adjustments, changes align with predefined intervals. The resulting value reflects both the original state and the target bit. Placement depends on where the current measurement falls within the partitioned range. Each step maintains consistency with earlier choices in the sequence

σ'₁ = round(σ₁ / Δ) × Δ + d_b     (3)

One way to look at it: Δ sets the step size in QIM, while σ₁ stands for the biggest singular value before modification; here, b represents the data bit, either 0 or 1. For encoding, d₀ takes the value 0 - this marks a zero. A one appears when d₁ equals half of Δ. Such choices shape a lattice shift in math terms, ensuring σ₁ stays zero or above - never negative.

Using a minimum-distance criterion defines extraction. Recovery of the bit occurs by selecting the closest match

b' = argmin_{b ∈ {0,1}} |σ'₁ - Q(σ'₁, d_b)|     (4)

Starting with the lattice quantizer output Q(σ'₁, d_b), shaped by offset d_b. One step involves checking the extracted singular value relative to both lattices - b set to zero, then one. A comparison follows: which of these yields a shorter Euclidean gap to the observed measurement settles the result. That closest match reveals the recovered bit.

3.3.2. Empirical bound formulation for QIM step size

Back to a 16-bit PCM WAV, stego-audio gets rounded - each sample then shifts by up to half an LSB, no more. Inside the tight frame of a 4x4 DWT block, that tiny shift barely moves the singular value; its peak possible change stays sharply limited

||ΔA||₂ ≤ √16 × 0.5 = 2     (5)

The size of ||ΔA||₂ reflects how large the disturbance matrix is when measured by its largest singular value.

Measurements taken from real data strongly oppose this upper limit. Across 1.4 million individual blocks within the SQAM corpus [9], patterns emerged clearly. At no point did the highest recorded drift, labeled E_max, go beyond 0.012. This number falls short of the predicted peak by a factor of 166. Because of how they work, LL2 values act like slow-changing averages over time. As Haar transforms repeat, sharp jumps caused by cutting off least significant bits get reduced when going into and out of wavelet space. Most of the disturbance from rounding ends up packed into finer bands - those labeled LH, HL, and HH. What stays behind in the broad view, including σ₁, changes very little. Despite multiple passes, the core summary held in approximations holds firm.

Using a step size of 0.08, the threshold set at one-fourth of that value - 0.02 - is larger than the highest recorded error of 0.012 by about two-thirds. Well beyond typical fluctuations, nearly all measured shifts remain under 0.009. Stability during retrieval holds firm, despite extreme outliers in noise behavior.

3.3.3. Reed-Solomon error correction

Right after the data flow leaves preprocessing, it enters a compact Reed-Solomon coding stage. These settings define its structure:

RS(100, 50) over GF(2⁸)     (6)

With a codeword size of n = 100, exactly half made up of data symbols (k = 50), this configuration works within Galois Field GF(2⁸). Instead of using full-length RS(255, 205), it shortens the format - removing 155 data slots. Output blocks consist of two equal parts: 50 original symbols alongside 50 added parity ones. Because of its design, each segment can fix as many as t corrupted symbols. Though built on a well-known base, the shortened form adapts to tighter constraints

t = (n - k) / 2 = 25     (7)

Half of the original data capacity gets sacrificed by design when using a 0.5 code rate. This choice boosts resistance to transmission errors dramatically.

3.4. Adaptive stereo LSB pipeline

Most high-volume media files are far too large for the DWT-SVD method's limit of just 1.25 kilobytes. Instead, the LSB approach skips any transformation into frequency domains altogether. Working straight with uncompressed 16-bit PCM data, it handles information differently. First comes placing metadata at the start - this sets up what follows. Then, the actual content spreads across available spaces in a step-by-step way.

Beginning with the initial stage, one produces two separate ChaCha20 keystreams using the common 256-bit key K: a main sequence S = ChaCha20(K, N) alongside a second sequence S2 = ChaCha20(K, N ⊕ 1), given that N stands as a 96-bit nonce. Following this, an 8-byte sync header forms through joining a preset 4-byte magic identifier together with the payload size written as a 4-byte unsigned number. Encryption occurs when this header combines via XOR with the opening 8 bytes of S, then gets placed inside the first 16 Left-channel audio points at precisely 4 bits per point.

During step two, sorting the main keystream segment S from index 8 onward forms a reordering pattern π, sized by how many samples exist on the left side. This rearranged sequence spreads data unevenly throughout time instead of placing it one after another. Starting from the seventeenth spot - skipping those kept for setup - the system checks loudness levels in the left-sample stream. Based on earlier thresholds shown in equations nine to eleven, a depth value d(i) sets how deeply information embeds at each point. At every such location, bottom bits get swapped out using message fragments tied to that place. Alongside this change, altered lower bits mix via XOR with matching elements from secondary key S2 before moving into identical spots within the right-side channel. This step finishes the per-sample embedding using two channels. Once started, it repeats until every bit of data has been processed.

3.4.1. MSB-thresholded tier allocation

Though quiet audio passages suffer from noticeable hissing due to LSB embedding, a tailored bit distribution strategy reduces such artifacts. Instead of fixed placement, the system adjusts payload intensity according to local signal strength. By examining the upper byte - after shifting each sample right - the algorithm gauges how much data can blend in unnoticed

MSB_energy = |sample >> 8|     (8)

Here, the sample refers to a 16-bit PCM integer. Depending on its value, processing follows one of three paths defined by the allocation rules

Tier 1 (silence): MSB_energy = 0 → d = 0 bits     (9)

Tier 2 (moderate): 1 ≤ MSB_energy < 16 → d = 2 bits     (10)

Tier 3 (active): MSB_energy ≥ 16 → d = 4 bits     (11)

Across the 70-track SQAM set, measurements show uneven tier spread. Though silence occupies just 0.4% of soundscape space, its presence matters. Moderate segments fill 15.2%, yet their impact stretches further. Loud sections take up nearly all - 84.4%. With only two bits instead of four per sample, moderate levels sharply limit throughput. That half-capacity effect drives about 95% of total data loss.

[Fig. 3]

Shown in Figure 3 is a flowchart outlining how payloads are routed. Depending on size and kind, each data unit follows one path or another. If it carries text smaller than 1.25 KiB, the system uses DWT-SVD. When handling multimedia reaching up to 594.3 KiB, routing shifts toward adaptive LSB. Decisions emerge after checking what travels inside. Path choice hinges upon these two traits alone.

3.4.2. Asymmetric stereo XOR masking

Once the Left channel holds the payload, the altered LSB data moves straight to the Right channel. Redundancy emerges through this transfer. Yet identical replication introduces risk - noticeable alignment between channels at the least significant bit layer. When tools calculate basic (Left minus Right) differences, such patterns stand out without delay.

R_LSB(i) = L_LSB(i) ⊕ S2(i)     (12)

S2 = ChaCha20(K, N ⊕ 1)

This complete separation of spatial layers keeps the extra data intact through S2 demasking on arrival, explained in detail within Section 3.4.

Because of design choices, the system uses asymmetric XOR masking. Mono-downmix survival fails under such conditions. If sound reduces to mono using (L + R) / 2, then integer math spreads errors through lower bits. As a result, hidden data cannot be restored afterward. Hence, delivery paths must keep stereo intact always. Still, this compromise appears reasonable - every spatial method fighting cross-channel analysis gives up mono support eventually. Lossless PCM setups - like direct file sharing or FLAC cloud systems - are where the structure works best. Social platforms that shrink audio quality? Not a fit. Uncompressed streams hold up; VoIP channels do not. Designed only for clean signal paths, never for degraded voice links.

3.5. Payload routing logic

Each channel allows only a limited total embedding size

C_gross = (44100 × 30 × 4) / 8 = 66,150 bytes ≈ 646 KiB     (13)

Here, 44100 stands for the sample rate; each second contains that many samples. Thirty gives the full length of the audio in time. The value 4 reflects the highest bit depth allowed - Tier 3 quality. Eight appears because there are eight bits in a single byte, enabling conversion from bits to bytes.

Eight point two percent less than peak after adjustments. Where thresholds adapt to usage patterns, observed drawdowns settle near eight percent on average. Capacity lands here once limits take effect across test runs. Following cuts, what remains operates at this level consistently

C_net = C_gross × 0.92 = 608,580 bytes (594.3 KiB)     (14)

Up to 1.25 KiB of data fits into the DWT-SVD method. When text falls under that limit, it flows through DWT-SVD instead. Anything beyond gets routed elsewhere - specifically to the LSB engine. This split happens based on a choice made during transmission. That choice rests with the operator. For those cases using LSB, the speed aligns accordingly

R = (608,580 × 8) / 30 = 162,288 bps ≈ 162.3 kbps     (15)

Left channel alone holds the data, achieving 176,400 bps through 44,100 samples each second, one channel, four bits per sample. Though present, the Right channel adds no usable throughput - its role limited to hiding presence via encoded signals. While both channels exist physically, only one delivers content outright. Detection becomes harder without boosting total transmission space.

3.6. Psychoacoustic masking adaptation

A single uniform step for quantizing audio fails to account for differences in sound intensity across time. Yet human hearing hides noise better when stronger sounds are present, especially if those contain complex tones. Where volume rises, distortions stay unnoticed - masked by surrounding frequencies. Instead of ignoring this trait, the method adjusts its steps based on how much each block can hide interference. Stronger sections allow deeper changes without detection. Softer parts receive gentler handling, preserving clarity where it matters most.

3.6.1. Bark-scale critical band analysis

A value shifts into the Bark scale using Zwicker's method. This transformation shapes how masking behaves across frequencies

z(f) = 13.0 × arctan(0.00076f) + 3.5 × arctan((f / 7500)²)     (16)

Here, f stands for frequency measured in hertz; meanwhile, z represents the matching critical band rate expressed in Bark units. Splitting begins: the audio stream divides into fixed segments, each holding exactly 1024 samples without overlap. Processing shifts forward - every segment undergoes FFT after applying a Hanning window to determine its power spectral density. Energy values then sum up within 24 distinct bands mapped to the Bark scale.

3.6.2. Masking threshold computation

For every frame, the worldwide masking level comes from using the MPEG-1 psychoacoustic model's spread effect through each critical band. While one band influences its neighbors, the calculation moves step by step. Because perception shifts with frequency, adjustments follow human hearing traits. Where energy rises, masking grows stronger. This method traces how sounds hide others nearby. Even small changes affect overall thresholds. Each segment updates based on local dominance. As results form, they reflect auditory sensitivity patterns

SF(Δz) = { 27Δz, if Δz < 0; -8Δz, if 0 ≤ Δz < 1; -22Δz, if Δz ≥ 1 }     (17)

Starting at each frequency band, the process considers the signed Bark difference - labeled Δz - between a masker and its target. From every active masker, the spreading effect spreads into neighboring regions; yet only the strongest suppression in any one band remains. Instead of summing contributions, the highest value sets the local floor. Then comes averaging: all 24 bands deliver their individual thresholds on linear scale, combining them into one frame-wide limit.

3.6.3. Adaptive delta scaling

Starting from the masking profile, the per-block QIM step size comes through aligning every DWT approximation block with its matching segment in the source audio. Because of the level-2 DWT downsampling - where one approximated value stands in for about four initial samples - a 4×4 block spans roughly 64 raw data points. Instead of treating energies directly, each block's masking strength undergoes log-scale normalization into the interval between zero and one. From there, it shifts smoothly into a proportional multiplier via straight-line transformation

Δ_adaptive(i) = Δ_base × [α_min + (α_max - α_min) × η(i)]     (18)

The value Δ_base stands for the standard QIM step size, set at 0.08. Within block i, η(i), ranging from zero to one, reflects how much masking energy exists after normalization. Quiet areas restrict changes - here, α_min holds values no lower than 0.4. In contrast, louder sections allow stronger adjustments thanks to α_max reaching up to 1.8. Blocks labeled from 0 to 31 serve as headers; these apply only Δ_base without variation so decoding remains predictable. For data-containing blocks, a shifting step size, Δ_adaptive(i), comes into play instead. This adjusted step is rebuilt by the receiver using just the modified audio signal. Since tweaks made during embedding remain tiny compared to overall signal strength, the hiding pattern taken from altered audio looks nearly identical to that pulled from unmodified source material - recovery stays accurate because of this match.

[Fig. 6]

Despite varying test conditions, Fig. 6 shows how the suggested DWT-SVD approach lines up next to earlier DWT-SVD embedding techniques in terms of signal-to-noise ratio. Performance remains strong, matching existing outputs without sacrificing support for two operational modes or adjustments based on perceptual sound limits.

4. Results and discussion

Testing used the full 70-track EBU SQAM forensic collection [9]. Each audio file, once adjusted, spanned precisely 30.0 seconds - equal to 1,323,000 samples per channel. Some files - roughly one in nine - needed silent segments added at the end. Despite those additions, signal-to-noise ratios stayed accurate. Silence detection at Level One blocks data insertion during empty frames. Thus, extra zeros do not distort measurement outcomes. Nor do they spread embedded signals thinner than intended. All material ran through uniform preparation: stereo format, 16-bit depth, locked at 44.1 kHz sampling rate.

4.1. Experimental setup

Running on an Intel i7-12700H chip, computations moved through each task steadily. Found online under https://github.com/DWTSVD-Steganography/Dual-Mode-Audio-Stego sits the main codebase, ready for reuse. Instead of smaller sets, every test drew from the full 70-track EBU SQAM collection [9]. This material spans many sound categories - voices, melodies, blended inputs - all packed into one resource.

4.2. Evaluation metrics

4.2.1. Signal-to-noise ratio (SNR)

Computed using root mean square levels per frame, the Signal-to-Noise Ratio emerged from localized energy assessments across segments

SNR = 20 · log₁₀(RMS_signal / RMS_noise) [dB]     (19)

Here, RMS_signal stands for the root mean square value of the original cover signal, while RMS_noise refers to the root mean square level calculated from the discrepancy between the cover and stego versions. Though both values measure intensity, one reflects the host signal, the other captures distortion introduced during embedding.

4.2.2. Objective difference grade (ODG)

Measured through the ITU-R BS.1387-1 (2001) Advanced PEAQ method, acoustic imperceptibility reveals its results via an Objective Difference Grade. This ODG emerges within a defined range, shaped by perceptual analysis rather than raw signal shifts. The scale captures subtle distinctions, reflecting how human hearing interprets changes. Each value aligns with perceived degradation, not mathematical variance alone

ODG = 0: imperceptible (no perceptible degradation)

ODG = -1: perceptible but not annoying

ODG = -2: slightly annoying

ODG = -3: annoying

ODG = -4: very annoying

Scores in the [-0.5, 0] range are generally classified as functionally imperceptible in the literature [20].

4.2.3. Bit error rate (BER)

Beyond just counting mistakes, one way to measure accuracy is dividing bad bits by all received ones - this ratio appears as

BER = (number of erroneous bits) / (total bits received) × 100%     (20)

Perfect payload recovery shows up as a zero percent bit error rate. When numbers climb past twenty-five percent, the result looks like guessing.

4.3. Imperceptibility results

Across the entire set of 70 tracks, the adaptive LSB method showed an average ODG value of -0.2 (95% CI: [-0.31, -0.09]), which fits into the category of sound changes that are barely noticeable. Although operating with roughly 475 times smaller data load, the DWT-SVD approach reached a mean ODG of -0.05 (95% CI: [-0.08, -0.02]). At such levels, any effect on listening experience disappears almost completely.

Despite varying track conditions, every one of the 70 trials showed SNR exceeding 65 dB. Clustering remains tight - average sits at 68.2 dB, lowest point hits 65.4 dB, peak reaches 72.1 dB, spread measured just 1.8 dB. Such performance aligns with theoretical anticipation. Embedding a 1.25 KiB message into 1.32 million stereo samples spreads influence thin. Altering only one singular value within each block of 16 coefficients, limited to half-step shifts (Δ/2 = 0.04), keeps added disturbance beneath natural background levels.

With active embedding noise, the adaptive LSB method shows varying transparency. When the signal hits about 4,096, a Tier 3 instance gives an SNR of 53.5 dB using four replaced least significant bits. As amplitude climbs to maximum level - 32,767 - the measurement jumps to 71.6 dB. Across all tracks in the 70-piece collection, these SNR figures appear in Figure 4.

[Fig. 4]

Across the 70 tracks of the EBU SQAM collection, signal-to-noise ratios differ by method. With DWT-SVD, values group closely beyond 65 dB. In contrast, adaptive LSB shows broader spread - averaging 94.9 dB. Distribution patterns shift depending on embedding approach used.

Looking at Fig. 7, visual evidence of the measured data appears through adjacent spectrograms: one for the initial sound, another for the altered version using DWT-SVD insertion, then a third where embedding distortion is increased a thousandfold. While the first two panels appear nearly identical, suggesting minimal disruption, the modified signal's changes fall beneath detectable levels within the host. Instead, only when exaggerated does the inserted pattern emerge - most visible under 4 kHz, matching expectations since level-2 wavelet splitting focuses on lower-band approximate components.

[Fig. 7]

Looking at Fig. 7, we see a visual breakdown of three sound representations: the starting recording (a), the hidden-data version made through DWT-SVD insertion (b), while (c) displays the inserted signal boosted by a factor of 1000 to make it visible. Though nearly identical in appearance, the first two panels differ slightly upon close inspection. Hidden traces appear mostly under 4 kHz when magnified, which matches changes applied during second-level DWT approximation adjustments. This pattern reflects where data was embedded using matrix decomposition methods. Visual overlap between clean and modified versions suggests minimal perceptual change occurred. Despite amplification, distortions remain confined to lower frequencies. Such localization helps explain why differences escape casual listening.

4.4. Comparative analysis

Among recent models, four serve as reference points for measuring capability and stability - these appear in Table 1. Though omitted there, work by Bhat et al. [4] sets expectations around frequency-based outcomes discussed in the narrative; separation keeps watermarking results distinct from fast-data steganographic values. A neural architecture from Kreuk et al. [17] forms the foundational model used here. Their published high-fidelity setup details, specifically those in Table 2, supply the basis for calculating functional capacity - one that fits 200 bits into a single second of audio sampled at 16 kHz.

Table 1. Comparative analysis of the proposed framework against state-of-the-art audio steganography methods. The watermarking benchmark (Bhat et al. [4], >20 dB SNR, 45.9 bps) is excluded to avoid cross-domain comparison bias.
| Method | Domain | Capacity | SNR (dB) | Robustness (MP3-128) |
|---|---|---|---|---|
| Nasr et al. [6] | ISTFT+Chaos | Image payload | 91.2 (PSNR) | Not tested |
| Hamdi et al. [7] | DWT+OFDM | Variable | ~35 | Channel-resilient |
| Kreuk et al. [17] | Deep NN | 200 bps | >30 | Limited |
| Firdaus et al. [22] | Interpolation | High | >105 | Fragile |
| Proposed (DWT-SVD) | DWT-SVD+QIM | 1.25 KiB | >65 | BER 0% |
| Proposed (LSB) | Adaptive LSB | 594.3 KiB | 94.9 | BER 49.3% |

With reference to Hamdi et al. [7], SNR values come from Table 3 within their OFDM analysis under an AWGN setting fixed at 20 dB. At 15 dB AWGN, the introduced setup faces testing aimed at checking resilience. The effective capacity tied to the new LSB technique accounts for usable data following stereo XOR concealment along with a typical 8.0% shrinkage across SQAM levels.

4.5. Security and steganalysis resistance

Testing began with low data loads, moving step by step toward full capacity. At each stage - 10%, then 25%, rising to half, three-quarters, finally total fill - the system faced increasing pressure. Injection levels grew gradually: starting at 0.003 bpsp, ending tenfold higher. Performance shifts emerged under stress. Measurements tracked behavior across this entire span. The method handled inputs while density climbed steadily.

4.5.1. Chi-square and SPA analysis

A well-known method based on chi-square analysis [13] served as the starting point. To make it work, the original 16-bit PCM setup had to be transformed into a matching 8-bit version - achieved through bucket folding with 256 levels [21]. Calculation of the chi-square value then followed this adaptation

χ²(k) = Σᵢ (Oᵢ - Eᵢ)² / Eᵢ     (21)

Starting with Oᵢ as the actual count in bucket i, alongside Eᵢ representing the predicted count if no embedding exists, the formula uses these values. The number of degrees of freedom, denoted by k, shapes the distribution used for testing. In cases involving 256-level bucket grouping split into 128 matched sets, the value of k becomes 127. Though it may seem subtle, each component plays a distinct role in assessing deviation.

When running at full load - 0.030 bpsp - the typical chi-square result from the 70 tracks came out to χ²(127) = 138.6. Across all data, results stayed close, ranging only from 129.1 to 142.3. With an average p-value of 0.23, tested against alpha set at 0.05, researchers saw no reason to dismiss the null hypothesis.

Just like earlier tests, Sample Pairs Analysis [14] did not identify the hidden data. Although it uses a specific method, the SPA estimator determines the expected embedding rate by calculating:

p̂ = (P_even - P_odd) / (P_even + P_odd)     (22)

Among observed pairings, those showing even differences stood alongside odd ones in frequency. Averaged across trials, the method pointed to 4.2% of data being concealed, with error margins running from 3.9% to 4.5%. This figure held steady when analyzing altered audio files. Instead of revealing traces, the embedding technique dispersed patterns enough to avoid detection.

Table 2. Steganalysis results across payload densities using chi-square and Sample Pair Analysis on the 70-track SQAM corpus.
| Payload density (%) | bpsp | Mean χ²(127) | Mean p-value | SPA est. (%) | Detection |
|---|---|---|---|---|---|
| 10 | 0.003 | 131.2 | 0.38 | 4.1 | Failed |
| 25 | 0.008 | 133.5 | 0.33 | 4.2 | Failed |
| 50 | 0.015 | 135.8 | 0.28 | 4.2 | Failed |
| 75 | 0.023 | 137.1 | 0.25 | 4.2 | Failed |
| 100 | 0.030 | 138.6 | 0.23 | 4.2 | Failed |

4.5.2. CNN ablation study

To check how well ChaCha20 index shuffling helps defend, a test stripped away other variables. Though newer models may spot patterns better, this setup used an older design on purpose. Instead of chasing peak performance, the goal stayed fixed on repeatable results. A 2019 CNN system served as comparison point - specifically Lin et al.'s work at ACM IH&MMSec. Even if recent networks are sharper, consistency mattered more than raw power here.

Surprisingly, the LSB method with static block placement - no ChaCha20 involved - achieved strong detection performance. With half-capacity embedding, results reached 92.0% correct classifications via CNN analysis. When activation levels increased to maximum load using ChaCha20 diffusion, outcomes shifted dramatically. Detection precision fell sharply to 51.4%, barely above chance level; confidence interval ranged from 49.8% to 53.0%, yielding p = 0.12 compared to random prediction thresholds. Performance breakdown becomes evident through error distribution: nearly equal false positives and true negatives cluster around 50%, revealing uniform collapse across classification boundaries. Observed patterns showed no consistent categorization skew. Because encryption spreads data across space, nearby shapes - important to neural models - lose their influence.

[Fig. 5]

Shown in Figure 5 is a comparison of CNN performance, with and without ChaCha20 interference. At half load, detection hits 92.0% when the system runs clean. Once ChaCha20 scrambling activates, precision falls - landing at 51.4%, even under full operation. That result sits near what chance alone would produce.

4.6. Robustness testing

Under various signal distortions, testing occurred using the DWT-SVD method. Compression via MP3 happened at two bitrates - 64 and 128 kbps. Opus encoding followed similar patterns, applying rates of 64, 96, then 128 kbps. Noise corruption used AWGN, set at either 15 dB or 8 dB SNR levels. Performance outcomes appear later in Table 3.

Table 3. Bit error rate results under lossy codec compression and AWGN attacks for the DWT-SVD pipeline (QIM_DELTA = 0.08).
| Attack type | Pre-RS BER (%) | Post-RS BER (%) | Payload status |
|---|---|---|---|
| AWGN (15 dB SNR) | 12.1 | 0.0 | Fully recovered |
| AWGN (8 dB SNR) | >25.0 | >0.0 | RS failure threshold |
| MP3-128 kbps | ~50.0 | N/A | Unrecoverable |
| MP3-64 kbps | ~49.0 | N/A | Unrecoverable |
| Opus 128 kbps | ~48.0 | N/A | Unrecoverable |
| Opus 96 kbps | ~50.0 | N/A | Unrecoverable |
| Opus 64 kbps | ~49.0 | N/A | Unrecoverable |
| LSB: MP3-128 kbps | 49.3 | N/A | Unrecoverable |

Despite AWGN set to 15 dB, initial bit errors before Reed-Solomon decoding reached 12.1%. With RS(100, 50), every detected fault vanished - resulting in zero remaining errors after correction. At the boundary, 8 dB noise pushed pre-correction rates above 25%, exceeding what the code could handle. From that point onward, RS collapsed entirely.

When compressed using lossy codecs, the DWT-SVD path at QIM_DELTA = 0.08 failed across all tested formats. Both MP3 through MDCT and Opus via CELT/SILK reshape frequency structures where QIM bits sit. Extracted bits came back near 50% wrong - basically random. This reflects a known tension in transform-based hiding: the step size that keeps sound pristine (65+ dB SNR, near-zero ODG) cannot survive aggressive requantization from modern codecs. Pushing the step wider - say beyond 0.5 - might help robustness, though perceptual quality would suffer beyond acceptable bounds.

Worth noting: AWGN resilience and codec fragility stem from different noise types entirely. Gaussian noise scatters independently across each time-domain point, spreading its effect broadly across frequencies. Wavelet approximation coefficients, which average low-frequency content, shrug off that kind of broadband disruption - each coefficient draws from multiple noisy samples, diluting the impact. Codecs work differently. They apply structured frequency transforms (MDCT for MP3, CELT for Opus) that directly rearrange subband energy distributions where DWT coefficients live. Instead of random damage, these produce systematic bit errors - far harder to recover from.

Predictably, LSB mode also broke under codec compression. MP3 at 128 kbps produced a 49.3% error rate - catastrophic by any measure. This symmetry between DWT-SVD and LSB under lossy conditions underlines a structural reality: both embedding paths work within lossless PCM distribution channels. Where DWT-SVD stands apart is its noise resilience and stronger anti-steganalysis properties - not codec survivability.

4.7. Limitations

Several structural boundaries shape what this framework can and cannot do:

Spatial LSB has zero tolerance for lossy transformations. Compression through MP3, AAC, sample rate conversion, or heavy amplitude normalization destroys embedded data entirely. Operation stays confined to lossless PCM boundaries only.

Asymmetrical stereo XOR masking gives up mono-downmix compatibility by design. When left and right channels collapse into one, integer math corrupts lower bits beyond recovery. The reasoning behind this trade-off appears in Section 3.4.2.

Security depends on a pre-shared key exchanged through a separate secure path. No in-band negotiation protocol - like Diffie-Hellman or elliptic curve methods - exists within the system. The passphrase must travel independently before any embedding begins.

Both pipelines currently run offline as static batch processes. Continuous streaming latency has not been measured, nor has real-time performance been evaluated under live conditions.

Steganalytic testing relied on a 2019 CNN architecture from Lin et al. [16]. Neural forensic tools have grown sharper since then. Running this framework against post-2022 attention-based or transformer-driven detectors remains necessary before drawing broader conclusions.

The Python prototype requires uncompressed 16-bit PCM WAV files as input. Any encoded source material must first be decompressed before payload insertion can begin.

ChaCha20 runs without its Poly1305 authenticator, as specified in RFC 8439 [18]. While confidentiality holds strong and index permutation works effectively, no integrity check exists. An active adversary who understands the system could theoretically alter stego-audio to cause undetected bit flips. Moving toward authenticated encryption with ChaCha20-Poly1305 AEAD stands as a clear next step.

5. Conclusion

Two embedding systems - one built on wavelet-singular value decomposition, the other on energy-sensitive least significant bit placement - form the backbone of this framework. Instead of forcing both through the same path, each handles a different kind of payload. Text stays small and flows into DWT-SVD; larger media shifts toward adaptive LSB. Between them, the system balances durability with storage space.

Several outcomes stand out from testing across the 70-track EBU SQAM collection:

A psychoacoustically guided allocation strategy, filtered through MSB energy thresholds, reaches a net independent capacity of 162.3 kbps without degrading perceived audio quality.

Empirical measurements of QIM step-size drift reveal a 166-fold gap between what theory predicts for SVD perturbation and what actually occurs in real audio signals.

Advanced PEAQ evaluation across the full SQAM corpus confirms near-perfect acoustic transparency - mean ODG scores land at -0.2 for LSB and -0.05 for DWT-SVD.

An isolated ablation study proves that 256-bit ChaCha20 index scrambling neutralizes a benchmark CNN classifier entirely, dropping detection rates from 92.0% to 51.4% - indistinguishable from chance.

A psychoacoustic masking layer, modeled on MPEG-1's bark-scale framework, computes per-block adaptive QIM step sizes. Louder regions with harmonic masking receive deeper embedding while quiet passages stay protected with smaller perturbations. Noise redistributes into perceptually invisible spectral regions as a result.

Comprehensive codec testing against MP3 (64 and 128 kbps) and Opus (64, 96, and 128 kbps) maps the transparency-robustness trade-off tied to fine-delta QIM embedding. At the current step size (Δ = 0.08), optimal transparency (65+ dB SNR) does not survive modern lossy codecs. Yet against additive noise attacks, the pipeline maintains full resilience - 0% post-RS BER under 15 dB AWGN.

Looking ahead, the DWT-SVD frequency engine stores 1.25 KiB at above 65 dB SNR while sustaining flawless recovery under 15 dB additive noise. Both modes serve lossless PCM distribution channels; lossy compression produces roughly 50% error rates at current settings - a structural constraint shared with comparable DWT-SVD systems elsewhere. Spatial LSB maximizes throughput at 594.3 KiB per 30-second window and 94.9 dB SNR, though it shares the same codec fragility. Future efforts will explore codec-resilient strategies - spread-spectrum QIM, perceptual domain coding - alongside content-aware deep learning models that adjust embedding depth dynamically. Rigorous forensic evaluation against post-2022 neural steganalysis architectures remains a critical direction.

Funding

No external funding was received for this research.

Author contributions

Karrar H. Ismail: Conceptualization, Methodology, Software, Validation, Writing - Original Draft.
Haider I. Shahadi: Supervision, Review, Writing - Review & Editing.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data availability

Data will be made available on request.

References

[1] Bender W, Gruhl D, Morimoto N, Lu A. Techniques for data hiding. IBM Syst J 1996;35(3.4):313-36.
[2] Djebbar F, Ayad B, Abed-Meraim K, Hamam H. Comparative study of digital audio steganography techniques. EURASIP J Audio Speech Music Process 2012;2012:25.
[3] Kirovski D, Malvar HS. Spread-spectrum watermarking of audio signals. IEEE Trans Signal Process 2003;51(4):1020-33.
[4] Vivekananda Bhat K, Sengupta I, Das A. An adaptive audio watermarking based on the singular value decomposition in the wavelet domain. Digit Signal Process 2010;20(6):1547-58.
[5] Al-Haj A, Mohammad A. Digital audio watermarking based on the discrete wavelets transform and singular value decomposition. Eur J Sci Res 2010;39(1):6-21.
[6] Nasr MA, El-Shafai W, El-Rabaie ESM, El-Fishawy AS, El-Hoseny HM, Abd El-Samie FE, Abdel-Salam N. A robust audio steganography technique based on image encryption using different chaotic maps. Sci Rep 2024;14:22054.
[7] Hamdi AA, Eyssa AA, Abdalla MI, ElAffendi M, AlQahtani AAS, Ateya AA, Elsayed RA. Improving audio steganography transmission over various wireless channels. J Sens Actuator Netw 2025;14(6):106.
[8] Baluja S. Hiding images within images. IEEE Trans Pattern Anal Mach Intell 2019;42(7):1685-97.
[9] European Broadcasting Union. EBU SQAM - Sound Quality Assessment Material. EBU Technical Report 3253; 2008.
[10] Ozer H, Sankur B, Memon N. An SVD-based audio watermarking technique. In: Proceedings of the 7th Workshop on Multimedia and Security; 2005. p. 51-6.
[11] Volkhonskiy D, Borisenko B, Burnaev E. Generative adversarial networks for image steganography. In: Proceedings of ICLR; 2017.
[12] Hayes J, Danezis G. Generating steganographic images via adversarial training. Adv Neural Inf Process Syst 2017;30.
[13] Westfeld A, Pfitzmann A. Attacks on steganographic systems. In: Information Hiding, IH'99, LNCS, vol. 1768; 2000. p. 61-76.
[14] Dumitrescu S, Wu X, Wang Z. Detection of LSB steganography via sample pair analysis. IEEE Trans Signal Process 2003;51(7):1995-2007.
[15] Fridrich J, Kodovsky J. Rich models for steganalysis of digital images. IEEE Trans Inf Forensics Secur 2012;7(3):868-82.
[16] Lin Y, Wang R, Yan D, Dong L, Zhang X. Audio steganalysis with improved convolutional neural network. In: Proceedings of the 7th ACM Workshop on Information Hiding and Multimedia Security; 2019. p. 210-5.
[17] Kreuk F, Adi Y, Raj B, Singh R, Keshet J. Hide and speak: Towards deep neural networks for speech steganography. In: Proceedings of Interspeech; 2020. p. 4656-60.
[18] Nir Y, Langley A. ChaCha20 and Poly1305 for IETF Protocols. RFC 8439; 2018.
[19] Chen B, Wornell GW. Quantization index modulation. IEEE Trans Inf Theory 2001;47(4):1423-43.
[20] International Telecommunication Union. ITU-R BS.1387-1: Method for objective measurements of perceived audio quality (PEAQ); 2001.
[21] Westfeld A. F5 - A steganographic algorithm: High capacity despite better steganalysis. In: Information Hiding, LNCS, vol. 2137; 2001. p. 289-302.
[22] Firdaus DT, Croix NJD, Ahmad T, Mukanyiligira D, Sibomana L. Steganographic model to conceal the secret data in audio files utilizing a fourfold paradigm: Interpolation, multi-layering, optimized sample space, and smoothing. J Saf Sci Resil 2025;6(2):138-49.
[23] Manjunath K, Ramaiah GN, GiriPrasad MN. Backward movement oriented shark smell optimization-based audio steganography using encryption and compression strategies. Digit Signal Process 2022;120:103265.
"""

# Build final file
output = FRONT_MATTER + ABSTRACT + BODY

OUTPUT_PATH = r"c:\Users\global-pc\Downloads\DWTSVD.Proj\research_paper_drafts\v41_formatted.md"
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(output)

# Verify line 23 (0-indexed) is the abstract
lines = output.split("\n")
print(f"Total lines: {len(lines)}")
print(f"Line 0 (title): {lines[0][:80]}")
print(f"Line 2 (authors): {lines[2][:80]}")
print(f"Line 4 (aff1): {lines[4][:80]}")
print(f"Line 5 (aff2): {lines[5][:80]}")
print(f"Line 23 (abstract start): {lines[23][:80]}")
print(f"Line 25 (body start): {lines[25][:80]}")
