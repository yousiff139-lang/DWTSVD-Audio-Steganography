import re

citation_map = {
    "1": "Bender 1996",
    "2": "Djebbar 2012",
    "3": "Kirovski 2003",
    "4": "Bhat 2010",
    "5": "Al-Haj 2010",
    "6": "Nasr 2024",
    "7": "Hamdi 2025",
    "8": "Baluja 2019",
    "9": "EBU 2008",
    "10": "Ozer 2005",
    "11": "Volkhonskiy 2017",
    "12": "Hayes 2017",
    "13": "Westfeld 2000",
    "14": "Dumitrescu 2003",
    "15": "Fridrich 2012",
    "16": "Lin 2019",
    "17": "Kreuk 2020",
    "18": "Nir 2018",
    "19": "Chen 2001",
    "20": "ITU 2001",
    "21": "Westfeld 2001",
    "22": "Firdaus 2025",
    "23": "Manjunath 2022"
}

refs_block = """6. References
[Bender 1996] Bender, W., Gruhl, D., Morimoto, N., Lu, A.: "Techniques for data hiding"; IBM Systems Journal, 35, 3.4 (1996), 313-336.
[Djebbar 2012] Djebbar, F., Ayad, B., Abed-Meraim, K., Hamam, H.: "Comparative study of digital audio steganography techniques"; EURASIP Journal on Audio, Speech, and Music Processing, 2012, 25 (2012).
[Kirovski 2003] Kirovski, D., Malvar, H. S.: "Spread-spectrum watermarking of audio signals"; IEEE Transactions on Signal Processing, 51, 4 (2003), 1020-1033.
[Bhat 2010] Vivekananda Bhat, K., Sengupta, I., Das, A.: "An adaptive audio watermarking based on the singular value decomposition in the wavelet domain"; Digital Signal Processing, 20, 6 (2010), 1547-1558.
[Al-Haj 2010] Al-Haj, A., Mohammad, A.: "Digital audio watermarking based on the discrete wavelets transform and singular value decomposition"; European Journal of Scientific Research, 39, 1 (2010), 6-21.
[Nasr 2024] Nasr, M. A., El-Shafai, W., El-Rabaie, E. S. M., El-Fishawy, A. S., El-Hoseny, H. M., Abd El-Samie, F. E., Abdel-Salam, N.: "A robust audio steganography technique based on image encryption using different chaotic maps"; Scientific Reports, 14 (2024), 22054.
[Hamdi 2025] Hamdi, A. A., Eyssa, A. A., Abdalla, M. I., ElAffendi, M., AlQahtani, A. A. S., Ateya, A. A., Elsayed, R. A.: "Improving Audio Steganography Transmission over Various Wireless Channels"; Journal of Sensor and Actuator Networks, 14, 6 (2025), 106.
[Baluja 2019] Baluja, S.: "Hiding images within images"; IEEE Transactions on Pattern Analysis and Machine Intelligence, 42, 7 (2019), 1685-1697.
[EBU 2008] European Broadcasting Union: "EBU SQAM -- Sound Quality Assessment Material"; EBU Technical Report 3253 (2008).
[Ozer 2005] Ozer, H., Sankur, B., Memon, N.: "An SVD-based audio watermarking technique"; Proceedings of the 7th Workshop on Multimedia and Security (2005), 51-56.
[Volkhonskiy 2017] Volkhonskiy, D., Borisenko, B., Burnaev, E.: "Generative adversarial networks for image steganography"; ICLR 2017 (2017).
[Hayes 2017] Hayes, J., Danezis, G.: "Generating steganographic images via adversarial training"; Advances in Neural Information Processing Systems, 30 (2017).
[Westfeld 2000] Westfeld, A., Pfitzmann, A.: "Attacks on steganographic systems"; Information Hiding, IH'99, LNCS 1768 (2000), 61-76.
[Dumitrescu 2003] Dumitrescu, S., Wu, X., Wang, Z.: "Detection of LSB steganography via sample pair analysis"; IEEE Transactions on Signal Processing, 51, 7 (2003), 1995-2007.
[Fridrich 2012] Fridrich, J., Kodovsky, J.: "Rich models for steganalysis of digital images"; IEEE Transactions on Information Forensics and Security, 7, 3 (2012), 868-882.
[Lin 2019] Lin, Y., Wang, R., Yan, D., Dong, L., Zhang, X.: "Audio steganalysis with improved convolutional neural network"; Proceedings of the 7th ACM Workshop on Information Hiding and Multimedia Security (2019), 210-215.
[Kreuk 2020] Kreuk, F., Adi, Y., Raj, B., Singh, R., Keshet, J.: "Hide and speak: Towards deep neural networks for speech steganography"; Interspeech 2020 (2020), 4656-4660.
[Nir 2018] Nir, Y., Langley, A.: "ChaCha20 and Poly1305 for IETF Protocols"; RFC 8439 (2018).
[Chen 2001] Chen, B., Wornell, G. W.: "Quantization index modulation"; IEEE Transactions on Information Theory, 47, 4 (2001), 1423-1443.
[ITU 2001] International Telecommunication Union: "ITU-R BS.1387-1: Method for objective measurements of perceived audio quality (PEAQ)" (2001).
[Westfeld 2001] Westfeld, A.: "F5 -- A steganographic algorithm: High capacity despite better steganalysis"; Information Hiding, LNCS 2137 (2001), 289-302.
[Firdaus 2025] Firdaus, D. T., Croix, N. J. D. L., Ahmad, T., Mukanyiligira, D., Sibomana, L.: "Steganographic model to conceal the secret data in audio files utilizing a fourfold paradigm: Interpolation, multi-layering, optimized sample space, and smoothing"; Journal of Safety Science and Resilience, 6, 2 (2025), 138-149.
[Manjunath 2022] Manjunath, K., Ramaiah, G. N., GiriPrasad, M. N.: "Backward movement oriented shark smell optimization-based audio steganography using encryption and compression strategies"; Digital Signal Processing, 120 (2022), 103265.
"""

def replacer(match):
    nums = [n.strip() for n in match.group(1).split(',')]
    replaced = []
    for num in nums:
        if num in citation_map:
            replaced.append(citation_map[num])
        else:
            return match.group(0) # Not a valid citation list, leave as is
    return "[" + ", ".join(replaced) + "]"

with open("v40_humanized.md", "r", encoding="utf-8") as f:
    content = f.read()

parts = content.split("6. References")
if len(parts) < 2:
    print("Error: Could not find '6. References' section.")
    exit(1)

main_body = parts[0]
new_body = re.sub(r'\[([0-9\s,]+)\]', replacer, main_body)

with open("v41_jucs_formatted.md", "w", encoding="utf-8") as f:
    f.write(new_body)
    f.write(refs_block)

print("Successfully wrote v41_jucs_formatted.md")
