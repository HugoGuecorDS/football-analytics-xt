from xt_model.grids import ZoneGrid

def test_coord_to_zone_bounds():
    g = ZoneGrid(120,80,12,8)
    # Bottom-left corner -> zone 0
    assert g.coord_to_zone(0,0) == 0
    # Top-right just inside bounds -> last zone
    assert g.coord_to_zone(119.999999,79.999999) == g.nx*g.ny - 1

def test_zone_bounds_consistency():
    g = ZoneGrid(120,80,12,8)
    for z in range(g.nx*g.ny):
        x0,x1,y0,y1 = g.zone_bounds(z)
        assert 0 <= x0 < x1 <= g.pitch_length
        assert 0 <= y0 < y1 <= g.pitch_width
