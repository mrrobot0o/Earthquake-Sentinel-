import tkinter as tk, folium, webbrowser, tempfile
from earthquake_sentinel.store import QuakeStore
def run_gui():
    root = tk.Tk(); root.title("Earthquake Sentinel")
    def draw_map():
        events = QuakeStore.fetch(min_mag=2.5)
        m = folium.Map(location=[20,0], zoom_start=2)
        for ev in events:
            folium.CircleMarker(
                location=[ev["latitude"], ev["longitude"]],
                radius=ev["mag"]*2,
                popup=f"{ev['place']} M{ev['mag']}",
                color="red"
            ).add_to(m)
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".html")
        m.save(tmp.name)
        webbrowser.open(tmp.name)
    tk.Button(root, text="Show Map", command=draw_map).pack()
    root.mainloop()
