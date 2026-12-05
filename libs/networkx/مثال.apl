استورد networkx
ج = networkx.Graph()
ج.add_edges_from([("أ", "ب"), ("ب", "ج"), ("ج", "د")])
اطبع("أقصر طريق:", networkx.shortest_path(ج, "أ", "د"))
اطبع("عدد العقد:", ج.number_of_nodes())
