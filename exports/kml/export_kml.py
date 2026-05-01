from pathlib import Path


def export_stub_kml(output_path: str) -> None:
    """Write a tiny sample KML for integration testing."""
    kml = """<?xml version="1.0" encoding="UTF-8"?>
<kml xmlns="http://www.opengis.net/kml/2.2">
  <Document>
    <name>planning_sample</name>
    <Placemark>
      <name>ODT sample</name>
      <description>confidence=high; source=demo</description>
      <Point>
        <coordinates>106.701,10.776,0</coordinates>
      </Point>
    </Placemark>
  </Document>
</kml>
"""
    Path(output_path).write_text(kml, encoding="utf-8")


if __name__ == "__main__":
    export_stub_kml("planning_sample.kml")
