import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from collections import deque
import math


class Graph:
    def __init__(self, directed=False):
        self.adj_list = {}
        self.directed = directed

    def clear(self):
        self.adj_list.clear()

    def add_vertex(self, v):
        if v not in self.adj_list:
            self.adj_list[v] = []

    def add_edge(self, u, v):
        self.add_vertex(u)
        self.add_vertex(v)
        if v not in self.adj_list[u]:
            self.adj_list[u].append(v)
        if not self.directed and u not in self.adj_list[v]:
            self.adj_list[v].append(u)

    def get_adj_list_text(self):
        if not self.adj_list:
            return "(Graf masih kosong)"
        lines = ["=== LIST KETETANGGAAN ==="]
        for node in sorted(self.adj_list):
            neighbors = ", ".join(sorted(self.adj_list[node]))
            lines.append(f"  {node} -> [{neighbors}]")
        return "\n".join(lines)

    def get_adj_matrix_text(self):
        nodes = sorted(self.adj_list.keys())
        if not nodes:
            return "(Graf masih kosong)"
        lines = ["=== MATRIKS KETETANGGAAN ==="]
        lines.append("    " + "  ".join(nodes))
        for u in nodes:
            row = ["1" if v in self.adj_list[u] else "0" for v in nodes]
            lines.append(f" {u}  " + "  ".join(row))
        return "\n".join(lines)

    def find_all_paths(self, start, end):
        if start not in self.adj_list or end not in self.adj_list:
            return []
        all_paths = []

        def dfs(current, path):
            if current == end:
                all_paths.append(list(path))
                return
            for neighbor in self.adj_list[current]:
                if neighbor not in path:
                    path.append(neighbor)
                    dfs(neighbor, path)
                    path.pop()

        dfs(start, [start])
        return all_paths

    def find_shortest_path(self, start, end):
        if start not in self.adj_list or end not in self.adj_list:
            return None
        queue = deque([[start]])
        visited = {start}
        while queue:
            path = queue.popleft()
            node = path[-1]
            if node == end:
                return path
            for neighbor in self.adj_list[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(path + [neighbor])
        return None

    def get_degrees_text(self):
        if not self.adj_list:
            return "(Graf masih kosong)"
        lines = ["=== DERAJAT SIMPUL ==="]
        if not self.directed:
            for node in sorted(self.adj_list):
                lines.append(f"  Simpul {node}: Degree = {len(self.adj_list[node])}")
        else:
            in_deg = {node: 0 for node in self.adj_list}
            for u in self.adj_list:
                for v in self.adj_list[u]:
                    in_deg[v] += 1
            for node in sorted(self.adj_list):
                lines.append(f"  Simpul {node}: In = {in_deg[node]}, Out = {len(self.adj_list[node])}")
        return "\n".join(lines)

    def has_cycle(self):
        visited = set()
        if self.directed:
            rec_stack = set()

            def dfs_dir(v):
                visited.add(v)
                rec_stack.add(v)
                for neighbor in self.adj_list[v]:
                    if neighbor not in visited:
                        if dfs_dir(neighbor):
                            return True
                    elif neighbor in rec_stack:
                        return True
                rec_stack.remove(v)
                return False

            for node in self.adj_list:
                if node not in visited and dfs_dir(node):
                    return True
            return False
        else:
            def dfs_undir(v, parent):
                visited.add(v)
                for neighbor in self.adj_list[v]:
                    if neighbor not in visited:
                        if dfs_undir(neighbor, v):
                            return True
                    elif neighbor != parent:
                        return True
                return False

            for node in self.adj_list:
                if node not in visited and dfs_undir(node, None):
                    return True
            return False


class GraphApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Graph Analyzer & Path Finder")
        self.root.geometry("980x640")
        self.root.minsize(900, 580)

        self.graph = Graph(directed=False)
        self.directed_var = tk.BooleanVar(value=False)

        self._build_ui()
        self.load_sample()  # Langsung muat contoh biar tidak kosong saat dibuka

    def _build_ui(self):
        # Layout utama: Kiri (Kontrol & Input), Kanan (Visualisasi & Output)
        main_frame = ttk.Frame(self.root, padding=10)
        main_frame.pack(fill=tk.BOTH, expand=True)

        left_panel = ttk.Frame(main_frame, width=320)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))

        right_panel = ttk.Frame(main_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # --- PANEL KIRI: Mode & Input ---
        mode_frame = ttk.LabelFrame(left_panel, text="1. Jenis Graf", padding=8)
        mode_frame.pack(fill=tk.X, pady=(0, 8))

        ttk.Radiobutton(mode_frame, text="Tak Berarah (Undirected)", variable=self.directed_var,
                        value=False, command=self.apply_graph).pack(anchor=tk.W)
        ttk.Radiobutton(mode_frame, text="Berarah (Directed)", variable=self.directed_var,
                        value=True, command=self.apply_graph).pack(anchor=tk.W)

        input_frame = ttk.LabelFrame(left_panel, text="2. Input List Ketetanggaan", padding=8)
        input_frame.pack(fill=tk.X, pady=(0, 8))

        ttk.Label(input_frame, text="Format: SIMPUL: tetangga1, tetangga2", font=("Segoe UI", 8)).pack(anchor=tk.W)
        self.adj_input = tk.Text(input_frame, height=8, width=32, font=("Consolas", 10))
        self.adj_input.pack(fill=tk.X, pady=5)

        btn_row1 = ttk.Frame(input_frame)
        btn_row1.pack(fill=tk.X)
        ttk.Button(btn_row1, text="Terapkan Graf", command=self.apply_graph).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 3))
        ttk.Button(btn_row1, text="Muat Contoh", command=self.load_sample).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=3)
        ttk.Button(btn_row1, text="Reset", command=self.clear_all).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(3, 0))

        # --- PANEL KIRI: Pencarian Jalur ---
        path_frame = ttk.LabelFrame(left_panel, text="3. Pencarian Jalur", padding=8)
        path_frame.pack(fill=tk.X, pady=(0, 8))

        node_row = ttk.Frame(path_frame)
        node_row.pack(fill=tk.X, pady=(0, 6))
        ttk.Label(node_row, text="Asal:").pack(side=tk.LEFT)
        self.start_entry = ttk.Entry(node_row, width=8)
        self.start_entry.pack(side=tk.LEFT, padx=(4, 12))
        ttk.Label(node_row, text="Tujuan:").pack(side=tk.LEFT)
        self.end_entry = ttk.Entry(node_row, width=8)
        self.end_entry.pack(side=tk.LEFT, padx=4)

        ttk.Button(path_frame, text="Cari Semua Jalur (DFS)", command=self.run_all_paths).pack(fill=tk.X, pady=2)
        ttk.Button(path_frame, text="Cari Jalur Terpendek (BFS)", command=self.run_shortest_path).pack(fill=tk.X, pady=2)

        # --- PANEL KIRI: Analisis ---
        analysis_frame = ttk.LabelFrame(left_panel, text="4. Analisis Graf", padding=8)
        analysis_frame.pack(fill=tk.X)

        ttk.Button(analysis_frame, text="Tampilkan List Ketetanggaan", command=self.show_adj_list).pack(fill=tk.X, pady=2)
        ttk.Button(analysis_frame, text="Tampilkan Matriks Ketetanggaan", command=self.show_adj_matrix).pack(fill=tk.X, pady=2)
        ttk.Button(analysis_frame, text="Derajat Simpul & Deteksi Siklus", command=self.show_analysis).pack(fill=tk.X, pady=2)

        # --- PANEL KANAN: Visualisasi Canvas & Output ---
        canvas_frame = ttk.LabelFrame(right_panel, text="Visualisasi Graf", padding=5)
        canvas_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 8))

        self.canvas = tk.Canvas(canvas_frame, bg="white", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Configure>", lambda e: self.draw_graph())

        output_frame = ttk.LabelFrame(right_panel, text="Output & Hasil Analisis", padding=5)
        output_frame.pack(fill=tk.X)

        self.output_box = scrolledtext.ScrolledText(output_frame, height=10, font=("Consolas", 10), state=tk.DISABLED)
        self.output_box.pack(fill=tk.X)

    def write_output(self, text):
        self.output_box.config(state=tk.NORMAL)
        self.output_box.delete("1.0", tk.END)
        self.output_box.insert(tk.END, text)
        self.output_box.config(state=tk.DISABLED)

    def load_sample(self):
        sample = "A: B, C\nB: D, E\nC: D, F\nD: E\nE: F\nF:"
        self.adj_input.delete("1.0", tk.END)
        self.adj_input.insert(tk.END, sample)
        self.start_entry.delete(0, tk.END)
        self.start_entry.insert(0, "A")
        self.end_entry.delete(0, tk.END)
        self.end_entry.insert(0, "F")
        self.apply_graph()

    def clear_all(self):
        self.adj_input.delete("1.0", tk.END)
        self.graph.clear()
        self.draw_graph()
        self.write_output("Graf berhasil di-reset.")

    def apply_graph(self):
        self.graph = Graph(directed=self.directed_var.get())
        raw_lines = self.adj_input.get("1.0", tk.END).strip().splitlines()

        for line in raw_lines:
            line = line.strip()
            if not line:
                continue
            if ":" not in line:
                messagebox.showwarning("Format Salah", f"Baris tidak valid (butuh tanda ':'):\n{line}")
                return
            node_part, neighbors_part = line.split(":", 1)
            u = node_part.strip().upper()
            if not u:
                continue
            self.graph.add_vertex(u)
            neighbors = [n.strip().upper() for n in neighbors_part.split(",") if n.strip()]
            for v in neighbors:
                self.graph.add_edge(u, v)

        self.draw_graph()
        self.show_adj_list()

    def show_adj_list(self):
        self.draw_graph()
        self.write_output(self.graph.get_adj_list_text())

    def show_adj_matrix(self):
        self.draw_graph()
        self.write_output(self.graph.get_adj_matrix_text())

    def show_analysis(self):
        self.draw_graph()
        deg_text = self.graph.get_degrees_text()
        siklus = "YA (Mengandung Siklus)" if self.graph.has_cycle() else "TIDAK (Acyclic)"
        self.write_output(f"{deg_text}\n\n=== DETEKSI SIKLUS ===\n  Status: {siklus}")

    def run_all_paths(self):
        start = self.start_entry.get().strip().upper()
        end = self.end_entry.get().strip().upper()
        if not start or not end:
            messagebox.showinfo("Input Kosong", "Masukkan simpul asal dan tujuan terlebih dahulu.")
            return

        paths = self.graph.find_all_paths(start, end)
        self.draw_graph()
        if not paths:
            self.write_output(f"Tidak ada jalur dari {start} ke {end}.")
            return

        lines = [f"=== SEMUA JALUR ({start} -> {end}) ===", f"Total ditemukan: {len(paths)} jalur\n"]
        for i, p in enumerate(paths, 1):
            lines.append(f"  {i}. {' -> '.join(p)}")
        self.write_output("\n".join(lines))

    def run_shortest_path(self):
        start = self.start_entry.get().strip().upper()
        end = self.end_entry.get().strip().upper()
        if not start or not end:
            messagebox.showinfo("Input Kosong", "Masukkan simpul asal dan tujuan terlebih dahulu.")
            return

        shortest = self.graph.find_shortest_path(start, end)
        if not shortest:
            self.draw_graph()
            self.write_output(f"Tidak ada jalur dari {start} ke {end}.")
            return

        self.draw_graph(highlight_path=shortest)
        self.write_output(
            f"=== JALUR TERPENDEK (BFS) ===\n"
            f"  Rute   : {' -> '.join(shortest)}\n"
            f"  Panjang: {len(shortest) - 1} langkah\n\n"
            f"(Rute ditandai warna hijau pada visualisasi graf)"
        )

    def draw_graph(self, highlight_path=None):
        self.canvas.delete("all")
        nodes = sorted(self.graph.adj_list.keys())
        if not nodes:
            return

        w = self.canvas.winfo_width() or 500
        h = self.canvas.winfo_height() or 350
        cx, cy = w / 2, h / 2
        radius = min(w, h) * 0.36
        node_r = 18

        # Hitung posisi melingkar tiap simpul
        positions = {}
        for i, node in enumerate(nodes):
            angle = 2 * math.pi * i / len(nodes) - math.pi / 2
            positions[node] = (cx + radius * math.cos(angle), cy + radius * math.sin(angle))

        # Buat set sisi yang di-highlight
        highlight_edges = set()
        if highlight_path and len(highlight_path) > 1:
            for i in range(len(highlight_path) - 1):
                u, v = highlight_path[i], highlight_path[i + 1]
                highlight_edges.add((u, v))
                if not self.graph.directed:
                    highlight_edges.add((v, u))

        # Gambar sisi (edges)
        drawn_undirected = set()
        for u in nodes:
            x1, y1 = positions[u]
            for v in self.graph.adj_list[u]:
                if not self.graph.directed:
                    if (v, u) in drawn_undirected:
                        continue
                    drawn_undirected.add((u, v))

                x2, y2 = positions[v]
                dx, dy = x2 - x1, y2 - y1
                dist = math.hypot(dx, dy) or 1
                # Potong garis tepat di tepi lingkaran simpul
                sx, sy = x1 + dx / dist * node_r, y1 + dy / dist * node_r
                ex, ey = x2 - dx / dist * node_r, y2 - dy / dist * node_r

                is_hl = (u, v) in highlight_edges
                color = "#16a34a" if is_hl else "#64748b"
                width = 3.5 if is_hl else 1.8
                arrow = tk.LAST if self.graph.directed else tk.NONE

                self.canvas.create_line(sx, sy, ex, ey, fill=color, width=width, arrow=arrow, arrowshape=(10, 12, 5))

        # Gambar simpul (vertices)
        highlight_nodes = set(highlight_path) if highlight_path else set()
        for node, (x, y) in positions.items():
            is_hl = node in highlight_nodes
            fill_color = "#bbf7d0" if is_hl else "#e0f2fe"
            outline_color = "#15803d" if is_hl else "#0284c7"

            self.canvas.create_oval(x - node_r, y - node_r, x + node_r, y + node_r,
                                    fill=fill_color, outline=outline_color, width=2.5)
            self.canvas.create_text(x, y, text=node, font=("Segoe UI", 11, "bold"), fill="#0f172a")


if __name__ == "__main__":
    root = tk.Tk()
    app = GraphApp(root)
    root.mainloop()