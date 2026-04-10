import tkinter as tk
from routing import load_graph

graph = load_graph("graph_data.csv")

def find_route():
    start = entry_start.get()
    end = entry_end.get()

    path, cost = graph.dijkstra(start, end)

    result.set("🚑 Route: " + " -> ".join(path) + "\nCost: " + str(cost))


root = tk.Tk()
root.title("Ambulance Routing System")
root.geometry("400x300")

tk.Label(root, text="Start Location").pack()
entry_start = tk.Entry(root)
entry_start.pack()

tk.Label(root, text="Destination").pack()
entry_end = tk.Entry(root)
entry_end.pack()

tk.Button(root, text="Find Route", command=find_route).pack(pady=10)

result = tk.StringVar()
tk.Label(root, textvariable=result, fg="blue").pack()

root.mainloop()
