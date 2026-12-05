من shapely.geometry استورد Point, Polygon
مربع = Polygon([(0, 0), (4, 0), (4, 4), (0, 4)])
اطبع("المساحة:", مربع.area)
اطبع("النقطة جوه؟", مربع.contains(Point(2, 2)))
