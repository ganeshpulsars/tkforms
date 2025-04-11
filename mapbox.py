"""

Reference website : https://github.com/TomSchimansky/TkinterMapView
"""
import tkintermapview


class MapBox(tkintermapview.TkinterMapView):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.add_right_click_menu_command(label="Satellite view", command=self.set_satellite_view, pass_coords=False)
        self.add_right_click_menu_command(label="Normal view", command=self.set_normal_view, pass_coords=False)
        self.add_right_click_menu_command(label="OpenStreetMap view", command=self.set_openstreetmap_view, pass_coords=False)

    @classmethod
    @property
    def tile_server_options(cls):
        t_s_list = [
            "google_normal",
            "google_satellite",
            "painting_style",
            "black_and_white",
            "detailed_hiking",
            "no_labels",
            "swisstopo_map",
            "openstreetmap",
        ]
        return t_s_list

    def set_satellite_view(self):
        try:
            self.set_tile_server("google_satellite")
        except Exception as e:
            raise e

    def set_normal_view(self):
        try:
            self.set_tile_server("google_normal")
        except Exception as e:
            raise e

    def set_openstreetmap_view(self):
        try:
            self.set_tile_server("openstreetmap")
        except Exception as e:
            raise e

    def get_address(self, lat: float, long: float) -> object:  # TODO: MG: Replace 'object'
        # TODO: MG: Currently giving 403 error. resolve
        try:
            address = tkintermapview.convert_coordinates_to_address(lat, long)
            print(address)
            return address
        except Exception as e:
            raise e

    def set_tile_server(self, tile_server: str = "default"):
        try:
            if tile_server == "google_normal":
                super().set_tile_server("https://mt0.google.com/vt/lyrs=m&hl=en&x={x}&y={y}&z={z}&s=Ga", max_zoom=22)  # google normal
            elif tile_server == "google_satellite":
                super().set_tile_server("https://mt0.google.com/vt/lyrs=s&hl=en&x={x}&y={y}&z={z}&s=Ga", max_zoom=22)  # google satellite
            elif tile_server == "painting_style":
                super().set_tile_server("http://c.tile.stamen.com/watercolor/{z}/{x}/{y}.png")  # painting style
            elif tile_server == "black_and_white":
                super().set_tile_server("http://a.tile.stamen.com/toner/{z}/{x}/{y}.png")  # black and white
            elif tile_server == "detailed_hiking":
                super().set_tile_server("https://tiles.wmflabs.org/hikebike/{z}/{x}/{y}.png")  # detailed hiking
            elif tile_server == "no_labels":
                super().set_tile_server("https://tiles.wmflabs.org/osm-no-labels/{z}/{x}/{y}.png")  # no labels
            elif tile_server == "swisstopo_map":
                super().set_tile_server("https://wmts.geo.admin.ch/1.0.0/ch.swisstopo.pixelkarte-farbe/default/current/3857/{z}/{x}/{y}.jpeg")  # swisstopo map
            elif tile_server == "openstreetmap":
                super().set_tile_server("https://a.tile.openstreetmap.org/{z}/{x}/{y}.png")  # OpenStreetMap (default)
            else:
                super().set_tile_server("https://a.tile.openstreetmap.org/{z}/{x}/{y}.png")  # OpenStreetMap (default)
        except Exception as e:
            raise e
