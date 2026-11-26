"""
Lab 08: ElGamal - Nonce Reuse Attack
IT4010E - Introduction to Cryptography and Security
"""

# ---------------------------------------------------------------------------
# Dataset
# ---------------------------------------------------------------------------
p = 95552571855512758838931826791459251019769786805418331004116987637225501521453
g = 2
g_a = 30830235116662899284371888138332536123855106370370527317876741729102828038282

GB_0 = 61078443944907540135559149192518503315098864116780697835784992182229203100944
GB_1 = 94027116721640382560628901552325318322340406357085853531014337257321040276214
GB_6 = 31582246140190397042889825940781403162886294643931483639505918117179207554036
GB_7 = 12753568787377827777069626163612201165222606771373551616795740342836030919950

ciphertexts = [
    (GB_0, 38922467505518474804448446761511814375029180030267443666344772743527104310635),  # 0
    (GB_1, 83672438047882773416302643979814814719892762945915539393325554355223431015057),  # 1
    (GB_1, 36996698308698519852950607205684006956693722239972008639302184484580393692085),  # 2
    (GB_1, 34838938810801520758174491006846279889506248592091881677456438500519105251633),  # 3
    (GB_1, 35013762552715112813296642254598686540240360520740723533849051769108022396264),  # 4
    (GB_0, 38922467505518474804448446761511814375029180030267443666344772743527104310635),  # 5
    (GB_6, 48642035245166085663672810883666533146635477335283141688082508969322891629011),  # 6
    (GB_7, 8154202338300051424566705827673382752034428560600667817962752577194793250903),   # 7
]

known_index = 1
x_known = 210315799752932871275385655158625349661

expected = {
    2: 11414817998352517241632511775950081130644924184707708450948131510278612237527,
    3: 37647135417842058436058856581393711404732674393379078241248765292980707272523,
    4: 83255510639352351944296738375247527864920310643882061203234015571496556961717,
}


# ---------------------------------------------------------------------------
# Function 1: detect nonce reuse - O(N)
# ---------------------------------------------------------------------------
def detect_reuse(ciphertexts):
    """
    input:   list of (g^b, y) pairs
    output:  dict mapping each g^b to the list of indices of ciphertexts
             that share that g^b
    Chay O(N): mot lan duyet + dict (hash table), moi lan chen la O(1) trung binh.
    """
    groups = {}
    for idx, (gb, _y) in enumerate(ciphertexts):
        groups.setdefault(gb, []).append(idx)
    return groups


# ---------------------------------------------------------------------------
# Function 2: recover plaintexts from one known plaintext
# ---------------------------------------------------------------------------
def recover_with_known_plain(group_indices, known_index, ciphertexts, x_known, p):
    """
    input:
      group_indices: indices sharing the same g^b (nonce reuse group)
      known_index:   one index in that group whose plaintext x_known is known
      ciphertexts:   list of (g^b, y) pairs
      x_known:       known plaintext
      p:             modulus
    output:
      dict: index -> recovered plaintext for all indices in the group

    Ly thuyet:
      mask = g^{ab} = y_known * x_known^{-1}  (mod p)
      x_i  = y_i * mask^{-1}                  (mod p)
    """
    if known_index not in group_indices:
        raise ValueError("known_index must belong to group_indices")

    y_known = ciphertexts[known_index][1]

    # g^{ab} = y_known * x_known^{-1} mod p   (pow(x, -1, p): Python >= 3.8)
    mask = (y_known * pow(x_known, -1, p)) % p
    mask_inv = pow(mask, -1, p)

    recovered = {}
    for i in group_indices:
        y_i = ciphertexts[i][1]
        recovered[i] = (y_i * mask_inv) % p
    return recovered


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # 1) Detect reuse
    groups = detect_reuse(ciphertexts)
    reuse_groups = {gb: idxs for gb, idxs in groups.items() if len(idxs) > 1}

    print("=== Step 1: Detect nonce reuse ===")
    for gb, idxs in groups.items():
        tag = "REUSED" if len(idxs) > 1 else "unique"
        print(f"g^b = {str(gb)[:20]}...  -> indices {idxs}  [{tag}]")

    # 2) Recover plaintexts in the group containing the known index
    print("\n=== Step 2: Recover plaintexts using known x_1 ===")
    target_group = next(idxs for idxs in reuse_groups.values() if known_index in idxs)
    recovered = recover_with_known_plain(target_group, known_index, ciphertexts, x_known, p)

    for i in sorted(recovered):
        note = "(known)" if i == known_index else ""
        print(f"x_{i} = {recovered[i]} {note}")

    # 3) Verify against the expected values from the assignment
    print("\n=== Step 3: Verify ===")
    assert recovered[known_index] == x_known
    for i, val in expected.items():
        status = "OK" if recovered[i] == val else "MISMATCH"
        print(f"x_{i}: {status}")

    # Nhan xet them: nhom {0, 5} cung g^b va cung y => cung plaintext
    # (khong co plaintext biet truoc nen khong khoi phuc duoc gia tri cu the).
    for gb, idxs in reuse_groups.items():
        if known_index not in idxs:
            ys = {ciphertexts[i][1] for i in idxs}
            if len(ys) == 1:
                print(f"\nNote: indices {idxs} have identical (g^b, y) -> the same plaintext "
                      f"(same message encrypted twice with the same nonce).")
