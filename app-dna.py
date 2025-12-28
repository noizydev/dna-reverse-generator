import streamlit as st
import time
import matplotlib.pyplot as plt
import random
import string
import pandas as pd

# ALGORITMA UTAMA
def reverse_string_iterative(s: str) -> str:
    reversed_str = ""
    for char in s:
        reversed_str = char + reversed_str
    return reversed_str

def reverse_string_recursive(s: str) -> str:
    if len(s) <= 1:
        return s
    return s[-1] + reverse_string_recursive(s[:-1])
# END

def generate_dna_sequence(length):
    return ''.join(random.choices('ACGT', k=length))

def benchmark_algorithm(func, input_str, iterations=100):
    total_time = 0
    for _ in range(iterations):
        start_time = time.perf_counter()
        func(input_str)
        end_time = time.perf_counter()
        total_time += (end_time - start_time)
    return total_time / iterations
DNA_SAMPLES = {
    "Gen Insulin Manusia (INS)": "ATGGCCCTGTGGATGCGCCTCCTGCCCCTGCTGGCGCTGCTGGCCCTCTGGGGACCTGACCCAGCCGCAGCCTTTGTGAACCAACACCTGTGCGGCTCACACCTGGTGGAAGCTCTCTACCTAGTGTGCGGGGAACGAGGCTTCTTCTACACACCCAAGACCCGCCGGGAGGCAGAGGACCTGCAGGTGGGGCAGGTGGAGCTGGGCGGGGGCCCTGGTGCAGGCAGCCTGCAGCCCTTGGCCCTGGAGGGGTCCCTGCAGAAGCGTGGCATTGTGGAACAATGCTGTACCAGCATCTGCTCCCTCTACCAGCTGGAGAACTACTGCAACTAGACGCAGCCCGCAGGCAGCCCCACACCCGCCGCCTCCTGCACCGAGAGAGATGGAATAAAGCCCTTGAACCAGC",
    "SARS-CoV-2 Spike Protein (Partial)": "ATGTTTGTTTTTCTTGTTTTATTGCCACTAGTCTCTAGTCAGTGTGTTAATCTTACAACCAGAACTCAATTACCCCCTGCATACACTAATTCTTTCACACGTGGTGTTTATTACCCTGACAAAGTTTTCAGATCCTCAGTTTTACATTCAACTCAGGACTTGTTCTTACCTTTCTTTTCCAATGTTACTTGGTTCCATGCTATACATGTCTCTGGGACCAATGGTACTAAGAGGTTTGATAACCCTGTCCTACCATTTAATGATGGTGTTTATTTTGCTTCCACTGAGAAGTCTAACATAATAAGAGGCTGGATTTTTGGTACTACTTTAGATTCGAAGACCCAGTCCCTACTTATTGTTAATAACGCTACTAATGTTGTTATTAAAGTCTGTGAATTTCAATTTTGTAATGATCCATTTTTGGGTGTTTATTACCACAAAAACAACAAAAGTTGGATGGAAAGTGAGTTCAGAGTTTATTCTAGTGCGAATAATTGCACTTTTGAATATGTCTCTCAGCCTTTTCTTATGGACCTTGAAGGAAAACAGGGTAATTTCAAAAATCTTAGGGAATTTGTGTTTAAGAATATTGATGGTTATTTTAAAATATATTCTAAGCACACGCCTATTAATTTAGTGCGTGATCTCCCTCAGGGTTTTTCGGCTTTAGAACCATTGGTAGATTTGCCAATAGGTATTAACATCACTAGGTTTCAAACTTTACTTGCTTTACATAGAAGTTATTTGACTCCTGGTGATTCTTCTTCAGGTTGGACAGCTGGTGCTGCAGCTTATTATGTGGGTTATCTTCAACCTAGGACTTTTCTATTAAAATATAATGAAAATGGAACCATTACAGATGCTGTAGACTGTGCACTTGACCCTCTCTCAGAAACAAAGTGTACGTTGAAATCCTTCACTGTAGAAAAAGGAATCTATCAAACTTCTAACTTTAGAGTCCAACCAACAGAATCTATTGTTAGATTTCCTAATATTACAAACTTGTGCCCTTTTGGTGAAGTTTTTAACGCCACCAGATTTGCATCTGTTTATGCTTGGAACAGGAAGAGAATCAGCAACTGTGTTGCTGATTATTCTGTCCTATATAATTCCGCATCATTTTCCACTTTTAAGTGTTATGGAGTGTCTCCTACTAAATTAAATGATCTCTGCTTTACTAATGTCTATGCAGATTCATTTGTAATTAGAGGTGATGAAGTCAGACAAATCGCTCCAGGGCAAACTGGAAAGATTGCTGATTATAATTATAAATTACCAGATGATTTTACAGGCTGCGTTATAGCTTGGAATTCTAACAATCTTGATTCTAAGGTTGGTGGTAATTATAATTACCTGTATAGATTGTTTAGGAAGTCTAATCTCAAACCTTTTGAGAGAGATATTTCAACTGAAATCTATCAGGCCGGTAGCACACCTTGTAATGGTGTTGAAGGTTTTAATTGTTACTTTCCTTTACAATCATATGGTTTCCAACCCACTAATGGTGTTGGTTACCAACCATACAGAGTAGTAGTACTTTCTTTTGAACTTCTACATGCACCAGCAACTGTTTGTGGACCTAAAAAGTCTACTAATTTGGTTAAAAACAAATGTGTCAATTTCAACTTCAATGGTTTAACAGGCACAGGTGTTCTTACTGAGTCTAACAAAAAGTTTCTGCCTTTCCAACAATTTGGCAGAGACATTGCTGACACTACTGATGCTGTCCGTGATCCACAGACACTTGAGATTCTTGACATTACACCATGTTCTTTTGGTGGTGTCAGTGTTATAACACCAGGAACAAATACTTCTAACCAGGTTGCTGTTCTTTATCAGGATGTTAACTGCACAGAAGTCCCTGTTGCTATTCATGCAGATCAACTTACTCCTACTTGGCGTGTTTATTCTACAGGTTCTAATGTTTTTCAAACACGTGCAGGCTGTTTAATAGGGGCTGAACATGTCAACAACTCATATGAGTGTGACATACCCATTGGTGCAGGTATATGCGCTAGTTATCAGACTCAGACTAATTCTCGTCGGCGGGCACGTAGTGTAGCTAGTCAATCCATCATTGCCTACACTATGTCACTTGGTGCAGAAAATTCAGTTGCTTACTCTAATAACTCTATTGCCATACCCACAAATTTTACTATTAGTGTTACCACAGAAATTCTACCAGTGTCTATGACCAAGACATCAGTAGATTGTACAATGTACATTTGTGGTGATTCAACTGAATGCAGCAATCTTTTGTTGCAATATGGCAGTTTTTGTACACAATTAAACCGTGCTTTAACTGGAATAGCTGTTGAACAAGACAAAAACACCCAAGAAGTTTTTGCACAAGTCAAACAAATTTACAAAACACCACCAATTAAAGATTTTGGTGGTTTTAATTTTTCACAAATATTACCAGATCCATCAAAACCAAGCAAGAGGTCATTTATTGAAGATCTACTTTTCAACAAAGTGACACTTGCAGATGCTGGCTTCATCAAACAATATGGTGATTGCCTTGGTGATATTGCTGCTAGAGACCTCATTTGTGCACAAAAGTTTAACGGCCTTACTGTTTTGCCACCTTTGCTCACAGATGAAATGATTGCTCAATACACTTCTGCACTGTTAGCGGGTACAATCACTTCTGGTTGGACCTTTGGTGCAGGTGCTGCATTACAAATACCATTTGCTATGCAAATGGCTTATAGGTTTAATGGTATTGGAGTTACACAGAATGTTCTCTATGAGAACCAAAAATTGATTGCCAACCAATTTAATAGTGCTATTGGCAAAATTCAAGACTCACTTTCTTCCACAGCAAGTGCACTTGGAAAACTTCAAGATGTGGTCAACCAAAATGCACAAGCTTTAAACACGCTTGTTAAACAACTTAGCTCCAATTTTGGTGCAATTTCAAGTGTTTTAAATGATATCCTTTCACGTCTTGACAAAGTTGAGGCTGAAGTGCAAATTGATAGGTTGATCACAGGCAGACTTCAAAGTTTGCAGACATATGTGACTCAACAATTAATTAGAGCTGCAGAAATCAGAGCTTCTGCTAATCTTGCTGCTACTAAAATGTCAGAGTGTGTACTTGGACAATCAAAAAGAGTTGATTTTTGTGGAAAGGGCTATCATCTTATGTCCTTCCCTCAGTCAGCACCTCATGGTGTAGTCTTCTTGCATGTGACTTATGTCCCTGCACAAGAAAAGAACTTCACAACTGCTCCTGCCATTTGTCATGATGGAAAAGCACACTTTCCTCGTGAAGGTGTCTTTGTTTCAAATGGCACACACTGGTTTGTAACACAAAGGAATTTTTATGAACCACAAATCATTACTACAGACAACACATTTGTGTCTGGTAACTGTGATGTTGTAATAGGAATTGTCAACAACACAGTTTATGATCCTTTGCAACCTGAATTAGACTCATTCAAGGAGGAGTTAGATAAATATTTTAAGAATCATACATCACCAGATGTTGATTTAGGTGACATCTCTGGCATTAATGCTTCAGTTGTAAACATTCAAAAAGAAATTGACCGCCTCAATGAGGTTGCCAAGAATTTAAATGAATCTCTCATCGATCTCCAAGAACTTGGAAAGTATGAGCAGTATATAAAATGGCCATGGTACATTTGGCTAGGTTTTATAGCTGGCTTGATTGCCATAGTAATGGTGACAATTATGCTTTGCTGTATGACCAGTTGCTGTAGTTGTCTCAAGGGCTGTTGTTCTTGTGGATCCTGCTGCAAATTTGATGAAGACGACTCTGAGCCAGTGCTCAAAGGAGTCAAATTACATTACACATAA",
    "E. coli Bakteri Plasmid": "ATGAAACGCATTAGCACCACCATTACCACCACCATCACCATTACCACAGGTAACGGTGCGGGCTGACGCGTACAGGAAACACAGAAAAAAGCCCGCACCTGACAGTGCGGGCTTTTTTTTTCGACCAAAGGTAACGAGGTAACAACCATGCGAGTGTTGAAGTTCGGCGGTACATCAGTGGCAAATGCAGAACGTTTTCTGCGTGTTGCCGATATTCTGGAAAGCAATGCCAGGCAGGGGCAGGTGGCCACCGTCCTCTCTGCCCCCGCCAAAATCACCAACCACCTGGTGGCGATGATTGAAAAAACCATTAGCGGCCAGGATGCTTTACCCAATATCAGCGATGCCGAACGTATTTTTGCCGAACTTTTGACGGGACTCGCCGCCGCCCAGCCGGGGTTCCCGCTGGCGCAATTGAAAACTTTCGTCGATCAGGAATTTGCCCAAATAAAACATGTCCTGCATGGCATTAGTTTGTTGGGGCAGTGCCCGGATAGCATCAACGCTGCGCTGATTTGCCGTGGCGAGAAAATGTCGATCGCCATTATGGCCGGCGTATTAGAAGCGCGCGGTCACAACGTTACTGTTATCGATCCGGTCGAAAAACTGCTGGCAGTGGGGCATTACCTCGAATCTACCGTCGATATTGCTGAGTCCACCCGCCGTATTGCGGCAAGCCGCATTCCGGCTGATCACATGGTGCTGATGGCAGGTTTCACCGCCGGTAATGAAAAAGGCGAACTGGTGGTGCTTGGACGCAACGGTTCCGACTACTCTGCTGCGGTGCTGGCTGCCTGTTTACGCGCCGATTGTTGCGAGATTTGGACGGACGTTGACGGGGTCTATACCTGCGACCCGCGTCAGGTGCCCGATGCGAGGTTGTTGAAGTCGATGTCCTACCAGGAAGCGATGGAGCTTTCCTACTTCGGCGCTAAAGTTCTTCACCCCCGCACCATTACCCCCATCGCCCAGTTCCAGATCCCTTGCCTGATTAAAAATACCGGAAATCCTCAAGCACCAGGTACGCTCATTGGTGCCAGCCGTGATGAAGACGAATTACCGGTCAAGGGCATTTCCAATCTGAATAACATGGCAATGTTCAGCGTTTCTGGTCCGGGGATGAAAGGGATGGTCGGCATGGCGGCGCGCGTCTTTGCAGCGATGTCACGCGCCCGTATTTCCGTGGTGCTGATTACGCAATCATCTTCCGAATACAGCATCAGTTTCTGCGTTCCACAAAGCGACTGTGTGCGAGCTGAACGGGCAATGCAGGAAGAGTTCTACCTGGAACTGAAAGAAGGCTTACTGGAGCCGCTGGCAGTGACGGAACGGCTGGCCATTATCTCGGTGGTAGGTGATGGTATGCGCACCTTGCGTGGGATCTCGGCGAAATTCTTTGCCGCGCTGGCCCGCGCCAATATCAACATTGTCGCCATTGCTCAGGGATCTTCTGAACGCTCAATCTCTGTCGTGGTAAATAACGATGATGCGACCACTGGCGTGCGCGTTACTCATCAGATGCTGTTCAATACCGATCAGGTTATCGAAGTGTTTGTGATTGGCGTCGGTGGCGTTGGCGGTGCGCTGCTGGAGCAACTGAAGCGTCAGCAAAGCTGGCTGAAGAATAAACATATCGACTTACGTGTCTGCGGTGTTGCCAACTCGAAGGCTCTGCTCACCAATGTACATGGCCTTAATCTGGAAAACTGGCAGGAAGAACTGGCGCAAGCCAAAGAGCCGTTTAATCTCGGGCGCTTAATTCGCCTCGTGAAAGAATATCATCTGCTGAACCCGGTCATTGTTGACTGCACCTCCAGTCCGGATAATGTTCTGACGAATGGCGGCGTGTTGGCCGTTCACGGTTGGGACATCTACTCACGCGAGTATTTATATCTGACGGTGAACGTGAAGCGTAGCGATCCGCTGCAGCTGATTGTTGCCGCACGCCTGCAGGCTGGCGCAAACTGGGATTACTACAAAGAAGATGACAACATCTGCGCTCATCTGAAAACCTACCCTGGCCAACCGCTGCGCGATAAGGACCGGCAGCGTGTCAACGATCAAGAGCTTTTGGATGGCTTATCTGACGCTCCTGATCTGGACGTGCTGAACGTTCTGGAATTGACCTTAAGGGGAATGCTGGGCGAGCTTACCTGA"
}

def main():
    st.set_page_config(
        page_title="DNA Sequence Reversal Analysis",
        page_icon="🧬",
        layout="wide"
    )
    st.title("🧬 Analisis Efisiensi Algoritma Reverse Sequence pada Pemetaan Genom DNA")
    st.markdown("### Perbandingan Iteratif vs Rekursif dalam Pemrosesan Untai DNA (5' ke 3')")
    
    st.markdown("""
    <div style='background-color: #e8f4f8; padding: 15px; border-radius: 10px; border-left: 5px solid #2196F3;'>
        <p style='margin: 0; color: #1565C0;'>
            Aplikasi ini mensimulasikan proses pembalikan sekuens DNA 
            yang merupakan tahapan krusial dalam analisis genetik, PCR (Polymerase Chain Reaction), 
            dan pencarian <i>reverse complement</i> untuk identifikasi primer.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    tab1, tab2, tab3 = st.tabs(["🧪 Analisis Utama", "📊 Benchmark Kompleksitas", "📚 Dokumentasi Bioinformatika"])
    
    with tab1:
        st.header("Input Data Genomik")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            input_method = st.radio(
                "Pilih Metode Input:",
                ["Generate Random DNA Sequence", "Gunakan Sampel Biologis Nyata"],
                horizontal=True
            )
            
            if input_method == "Generate Random DNA Sequence":
                length = st.slider(
                    "Panjang Sekuens (bp - base pairs):",
                    min_value=10,
                    max_value=10000,
                    value=100,
                    step=10
                )
                
                if st.button("🧬 Generate DNA Sequence"):
                    st.session_state.dna_sequence = generate_dna_sequence(length)
                    st.success(f"✅ DNA Sequence berhasil di-generate ({length} bp)")
            
            else: 
                sample_choice = st.selectbox(
                    "Pilih Sampel Nyata:",
                    list(DNA_SAMPLES.keys())
                )
                
                if st.button("📥 Load Sample Dataset"):
                    st.session_state.dna_sequence = DNA_SAMPLES[sample_choice]
                    st.success(f"✅ Sample '{sample_choice}' berhasil dimuat ({len(DNA_SAMPLES[sample_choice])} bp)")
        
        with col2:
            st.info(f"""
            **Nucleotides:**
            - A (Adenine)
            - C (Cytosine)
            - G (Guanine)
            - T (Thymine)
            
            **Panjang Saat Ini:**
            {len(st.session_state.get('dna_sequence', '')) if 'dna_sequence' in st.session_state else 0} bp
            """)
        
        if 'dna_sequence' in st.session_state and st.session_state.dna_sequence:
            st.markdown("---")
            st.subheader("Pilih Algoritma Pembalikan")
            
            algorithm = st.selectbox(
                "Metode:",
                ["Iteratif (Loop-based)", "Rekursif (Function Call Stack)"]
            )
            
            if st.button("🔄 Reverse DNA Sequence", type="primary"):
                input_seq = st.session_state.dna_sequence
                
                with st.spinner("Memproses pembalikan sekuens..."):
                    start = time.perf_counter()
                    
                    try:
                        if algorithm == "Iteratif (Loop-based)":
                            reversed_seq = reverse_string_iterative(input_seq)
                        else:
                            reversed_seq = reverse_string_recursive(input_seq)
                        
                        end = time.perf_counter()
                        exec_time = (end - start) * 1000  # konversi ke ms
                        
                        st.success(f"✅ Pembalikan selesai dalam {exec_time:.4f} ms")
                        col_res1, col_res2 = st.columns(2)
                        
                        with col_res1:
                            st.markdown("**🧬 Forward Strand (5' → 3')**")
                            st.code(input_seq[:200] + ("..." if len(input_seq) > 200 else ""), language="text")
                            st.caption(f"Panjang: {len(input_seq)} bp")
                        
                        with col_res2:
                            st.markdown("**🔄 Reverse Strand (3' ← 5')**")
                            st.code(reversed_seq[:200] + ("..." if len(reversed_seq) > 200 else ""), language="text")
                            st.caption(f"Panjang: {len(reversed_seq)} bp")
                        st.markdown("---")
                        metric_col1, metric_col2, metric_col3 = st.columns(3)
                        
                        with metric_col1:
                            st.metric("Algoritma", algorithm.split(" ")[0])
                        with metric_col2:
                            st.metric("Waktu Eksekusi", f"{exec_time:.4f} ms")
                        with metric_col3:
                            st.metric("Panjang Sequence", f"{len(input_seq)} bp")
                    
                    except RecursionError:
                        st.error("""
                        ⚠️ **STACK OVERFLOW ERROR!**
                        
                        Algoritma rekursif gagal karena sekuens DNA terlalu panjang.
                        Python memiliki batas rekursi ~1000 calls.
                        
                        **Solusi:**
                        - Gunakan algoritma Iteratif
                        - Kurangi panjang sekuens
                        
                        Ini menunjukkan keterbatasan rekursif dalam pemrosesan genom skala besar!
                        """)
    
    with tab2:
        st.header("📊 Benchmark Performa Algoritma")
        
        st.markdown("""
        Bagian ini menganalisis kompleksitas waktu kedua algoritma pada berbagai ukuran sekuens DNA.
        Ideal untuk memahami **scalability** dalam pemrosesan genom skala besar.
        """)
        
        bench_col1, bench_col2 = st.columns([1, 2])
        
        with bench_col1:
            st.subheader("Konfigurasi")
            input_sizes_str = st.text_input(
                "Ukuran Sekuens (bp), pisahkan dengan koma:",
                value="1, 2, 3, 4, 5, 6, 7, 8, 9",
                help="Masukkan angka integer dipisahkan koma. Contoh: 10, 200, 3000"
            )
            test_sizes = []
            try:
                raw_list = [x.strip() for x in input_sizes_str.split(',') if x.strip()]
                test_sizes = sorted(list(set([int(x) for x in raw_list if x.isdigit()])))
                
                if not test_sizes:
                    st.warning("⚠️ Masukkan minimal satu angka valid.")
                else:
                    st.caption(f"Testing points: {test_sizes}")
                    
            except ValueError:
                st.error("⚠️ Format salah. Pastikan hanya memasukkan angka dan koma.")

            iterations = st.number_input(
                "Iterasi per Test:",
                min_value=10,
                max_value=1000,
                value=30,
                step=10
            )
            
            run_benchmark = st.button("▶️ Jalankan Benchmark", type="primary", disabled=(len(test_sizes) == 0))
        
        with bench_col2:
            if run_benchmark and test_sizes:
                st.subheader("Hasil Benchmark")
                
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                iterative_times = []
                recursive_times = []
                safe_test_sizes = []
                
                for idx, size in enumerate(test_sizes):
                    status_text.text(f"Testing {size} bp... ({idx+1}/{len(test_sizes)})")
                    
                    test_seq = generate_dna_sequence(size)
                    iter_time = benchmark_algorithm(reverse_string_iterative, test_seq, iterations)
                    iterative_times.append(iter_time * 1000)  # ke ms
                    if size <= 1000:  # Batasi rekursif untuk mencegah stack overflow
                        try:
                            rec_time = benchmark_algorithm(reverse_string_recursive, test_seq, iterations)
                            recursive_times.append(rec_time * 1000)
                            safe_test_sizes.append(size)
                        except RecursionError:
                            recursive_times.append(None)
                            safe_test_sizes.append(size)
                    else:
                        recursive_times.append(None)
                        safe_test_sizes.append(size)
                    
                    progress_bar.progress((idx + 1) / len(test_sizes))
                
                status_text.text("✅ Benchmark selesai!")
                fig, ax = plt.subplots(figsize=(10, 6))
                
                ax.plot(safe_test_sizes, iterative_times, 'o-', label='Iteratif', linewidth=2, markersize=8)
                valid_recursive = [(s, t) for s, t in zip(safe_test_sizes, recursive_times) if t is not None]
                if valid_recursive:
                    rec_sizes, rec_times = zip(*valid_recursive)
                    ax.plot(rec_sizes, rec_times, 's-', label='Rekursif', linewidth=2, markersize=8)
                
                ax.set_xlabel('Panjang Sekuens DNA (bp)', fontsize=12)
                ax.set_ylabel('Waktu Eksekusi Rata-rata (ms)', fontsize=12)
                ax.set_title('Perbandingan Kompleksitas Waktu: Iteratif vs Rekursif\npada Pembalikan Sekuens DNA', fontsize=14, fontweight='bold')
                ax.legend(fontsize=11)
                ax.grid(True, alpha=0.3)
                
                st.pyplot(fig)
                st.markdown("### 📋 Data Numerik")
                
                df = pd.DataFrame({
                    'Panjang (bp)': safe_test_sizes,
                    'Iteratif (ms)': [f"{t:.6f}" for t in iterative_times],
                    'Rekursif (ms)': [f"{t:.6f}" if t is not None else "Stack Overflow" for t in recursive_times]
                })
                
                st.dataframe(df, use_container_width=True)
                st.markdown("### 🔍 Analisis")
                
                if len(iterative_times) >= 2:
                    st.info(f"""
                    **Kesimpulan:**
                    - Algoritma **Iteratif** konsisten dan scalable hingga ribuan bp
                    - Algoritma **Rekursif** rentan terhadap stack overflow pada sekuens panjang (>1000 bp)
                    - Untuk pemrosesan genom real (jutaan bp), **Iteratif adalah pilihan optimal**
                    """)
    
    with tab3:
        st.header("📚 Dokumentasi Bioinformatika")
        
        st.markdown("""
        ## 🧬 Pembalikan Sekuens DNA
        
        ### Mengapa Reverse Sequence Penting?
        
        Dalam bioinformatika dan genetika molekuler, pembalikan sekuens DNA adalah operasi fundamental yang digunakan dalam:
        
        1. **PCR (Polymerase Chain Reaction)**
           - Desain primer reverse untuk amplifikasi DNA
           - Primer harus komplementer dengan strand template (3' → 5')
        
        2. **Sequencing Analysis**
           - Data sequencing sering dibaca dari kedua arah (forward & reverse)
           - Perlu reverse sequence untuk alignment dan assembly
        
        3. **Reverse Complement**
           - Langkah pertama sebelum mencari komplemen basa
           - A ↔ T, C ↔ G (akan di-transform setelah reverse)
        
        4. **Database Searching**
           - BLAST dan alat bioinformatika lain sering mencari di kedua strand
           - Reverse sequence diperlukan untuk mencari match di antisense strand
        
        ---
        
        ## 🔬 Kompleksitas Algoritma dalam Konteks Genomik
        
        ### Algoritma Iteratif
        
        **Karakteristik:**
        - Kompleksitas Waktu: **O(n)** - linear terhadap panjang sekuens
        - Memory-efficient untuk sekuens panjang
        - Tidak ada overhead function call
        
        **Kelebihan untuk Genom:**
        - Dapat menangani sekuens sangat panjang (jutaan bp)
        - Performa konsisten dan predictable
        - Cocok untuk whole genome sequencing
        
        **Implementasi (Python):**
        ```python
        def reverse_string_iterative(s):
            reversed_str = ""
            for char in s:
                reversed_str = char + reversed_str
            return reversed_str
        ```
        **Pseudocode:**            
        ```
        function reverse_iterative(s):
            result = ""
            for i = length(s)-1 down to 0:
                result = result + s[i]
            return result
        ```
        
        ### Algoritma Rekursif
        
        **Karakteristik:**
        - Kompleksitas Waktu: **O(n)** - namun dengan overhead rekursi
        - Kompleksitas Ruang: **O(n)** untuk call stack + O(n) untuk hasil
        - Rentan **Stack Overflow** pada sekuens >1000 bp
        - Overhead function call setiap karakter
        
        **Keterbatasan untuk Genom:**
        - Python recursion limit: ~1000 calls
        - Gen rata-rata: 1000-4000 bp → **AKAN GAGAL**
        - Whole genome: jutaan bp → **TIDAK PRAKTIS**
        
        **Implementasi (Python):**
        ```python
        def reverse_string_recursive(s):
            if len(s) <= 1:
                return s
            return reverse_string_recursive(s[1:]) + s[0]
        ```
        **Pseudocode:**            
        ```
        function reverse_recursive(s):
            if length(s) <= 1:
                return s 
            return s[last] + reverse_recursive(s[0..last-1])

        ```
                
        ---
        
        ## 📊 Perbandingan Real-World
        
        | Ukuran Sekuens | Contoh Biologis | Iteratif | Rekursif |
        |----------------|-----------------|----------|----------|
        | 10-100 bp | Short primers, miRNA | ✅ Fast | ✅ Feasible |
        | 100-1000 bp | PCR products, genes | ✅ Fast | ⚠️ Risky |
        | 1000-10000 bp | Plasmids, operons | ✅ Fast | ❌ Stack Overflow |
        | 10000+ bp | Chromosomes, contigs | ✅ Optimal | ❌ Impossible |
        
        ---
        
        ## 🎯 Kesimpulan untuk Praktisi Bioinformatika
        
        **Gunakan Iteratif karena:**
        - Sekuens genom bervariasi dari puluhan hingga jutaan bp
        - Performa O(n) tanpa overhead rekursi
        - Tidak ada batasan ukuran input
        - Lebih mudah di-optimize compiler/interpreter
        
        **Rekursif hanya untuk:**
        - Teaching algorithm concepts
        - Sekuens sangat pendek (<100 bp) dengan jaminan
        - Demonstrasi akademik (seperti tugas ini!)
        
        ---
        
        ## 🔗 Referensi Lanjutan
        
        - **NCBI BLAST**: Algoritma pencarian sekuens dengan reverse complement
        - **BioPython**: Library Python untuk manipulasi sekuens biologis
        - **Primer3**: Tool desain primer yang menggunakan reverse sequence
        - **SAMtools**: Toolkit untuk analisis sequencing data (BAM/SAM files)
        """)
    st.markdown("---")
    st.caption(
    "Dibuat oleh:\n\n"
    "Daffandri Faiz Zhafransyah – 103012400056  \n"
    "Muhammad Alfian Nurhakim – 103012400377"
)


if __name__ == "__main__":
    main()