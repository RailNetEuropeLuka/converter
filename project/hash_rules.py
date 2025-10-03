from hasher import sha1_encrypt

BASE_URI = "http://data.europa.eu/949/functionalInfrastructure/"

# ------------------------------------------------
# OperationalPoint
# ------------------------------------------------
def make_operational_point_uri(uopid, optype, start=None, end=None, country=None, border=False):
    """
    Construct hashed URI for an OperationalPoint.

    Rules:
      Normal: {UOPID}+{OPType}+{ValidityDateStart}+{ValidityDateEnd}
      Border: {country}+{UOPID}+{OPType}+{ValidityDateStart}+{ValidityDateEnd}
    """
    if border:
        concat = "/".join([
            country,
            uopid,
            optype,
            start if start else "None",
            end if end else "None"
        ])
    else:
        concat = "/".join([
            uopid,
            optype,
            start if start else "None",
            end if end else "None"
        ])
    return BASE_URI + "operationalPoints/" + sha1_encrypt(concat)


# ------------------------------------------------
# OPTrack
# ------------------------------------------------
def make_optrack_uri(uopid, optype, op_start, op_end, trackid, track_start, track_end):
    """
    {UOPID}+{OPType}+{OPValidityDateStart}+{OPValidityDateEnd}+
    {OPTrackIdentification}+{Track_ValidityDateStart}+{Track_ValidityDateEnd}
    """
    concat = "/".join([
        uopid,
        optype,
        op_start if op_start else "None",
        op_end if op_end else "None",
        trackid,
        track_start if track_start else "None",
        track_end if track_end else "None"
    ])
    return BASE_URI + "tracks/" + sha1_encrypt(concat)


# ------------------------------------------------
# OPTrackTunnel
# ------------------------------------------------
def make_optrack_tunnel_uri(uopid, optype, op_start, op_end, trackid, track_start, track_end,
                            tunnelid, tunnel_start, tunnel_end):
    """
    {UOPID}+{OPType}+{OPValidityDateStart}+{OPValidityDateEnd}+
    {OPTrackIdentification}+{Track_ValidityDateStart}+{Track_ValidityDateEnd}+
    {OPTrackTunnelIdentification}+{TunnelValidityDateStart}+{TunnelValidityDateEnd}
    """
    concat = "/".join([
        uopid,
        optype,
        op_start if op_start else "None",
        op_end if op_end else "None",
        trackid,
        track_start if track_start else "None",
        track_end if track_end else "None",
        tunnelid,
        tunnel_start if tunnel_start else "None",
        tunnel_end if tunnel_end else "None"
    ])
    return BASE_URI + "tunnels/" + sha1_encrypt(concat)


# ------------------------------------------------
# OPTrackPlatform
# ------------------------------------------------
def make_optrack_platform_uri(uopid, optype, op_start, op_end, trackid, track_start, track_end,
                              platformid, platform_start, platform_end):
    """
    {UOPID}+{OPType}+{OPValidityDateStart}+{OPValidityDateEnd}+
    {OPTrackIdentification}+{Track_ValidityDateStart}+{Track_ValidityDateEnd}+
    {OPTrackPlatformIdentification}+{PlatfValidityDateStart}+{PlatfValidityDateEnd}
    """
    concat = "/".join([
        uopid,
        optype,
        op_start if op_start else "None",
        op_end if op_end else "None",
        trackid,
        track_start if track_start else "None",
        track_end if track_end else "None",
        platformid,
        platform_start if platform_start else "None",
        platform_end if platform_end else "None"
    ])
    return BASE_URI + "platformEdges/" + sha1_encrypt(concat)


# ------------------------------------------------
# OPSiding
# ------------------------------------------------
def make_opsiding_uri(uopid, optype, op_start, op_end, sidingid, siding_start, siding_end):
    """
    {UOPID}+{OPType}+{OPValidityDateStart}+{OPValidityDateEnd}+
    {OPSidingIdentification}+{ValidityDateStart}+{ValidityDateEnd}
    """
    concat = "/".join([
        uopid,
        optype,
        op_start if op_start else "None",
        op_end if op_end else "None",
        sidingid,
        siding_start if siding_start else "None",
        siding_end if siding_end else "None"
    ])
    return BASE_URI + "sidings/" + sha1_encrypt(concat)


# ------------------------------------------------
# OPSidingTunnel
# ------------------------------------------------
def make_opsiding_tunnel_uri(uopid, optype, op_start, op_end, sidingid, siding_start, siding_end,
                             siding_tunnel_id, tunnel_start, tunnel_end):
    """
    {UOPID}+{OPType}+{OPValidityDateStart}+{OPValidityDateEnd}+
    {OPSidingIdentification}+{OPSValidityDateStart}+{OPSValidityDateEnd}+
    {OPSidingTunnelIdentification}+{tunnel_ValidityDateStart}+{tunnel_ValidityDateEnd}
    """
    concat = "/".join([
        uopid,
        optype,
        op_start if op_start else "None",
        op_end if op_end else "None",
        sidingid,
        siding_start if siding_start else "None",
        siding_end if siding_end else "None",
        siding_tunnel_id,
        tunnel_start if tunnel_start else "None",
        tunnel_end if tunnel_end else "None"
    ])
    return BASE_URI + "tunnels/" + sha1_encrypt(concat)


# ------------------------------------------------
# SectionOfLine
# ------------------------------------------------
def make_section_of_line_uri(lineid, opstart, opend, start, end):
    """
    {SOLineIdentification}+{SOLOPStart}+{SOLOPEnd}+{ValidityDateStart}+{ValidityDateEnd}
    """
    concat = "/".join([
        lineid,
        opstart,
        opend,
        start if start else "None",
        end if end else "None"
    ])
    return BASE_URI + "sectionsOfLine/" + sha1_encrypt(concat)


# ------------------------------------------------
# SOLTrack
# ------------------------------------------------
def make_soltrack_uri(lineid, opstart, opend, sol_start, sol_end, sol_track_id, track_start, track_end):
    """
    {SOLineIdentification}+{SOLOPStart}+{SOLOPEnd}+{ValidityDateStart}+{ValidityDateEnd}+
    {SOLTrackIdentification}+{track_ValidityDateStart}+{track_ValidityDateEnd}
    """
    concat = "/".join([
        lineid,
        opstart,
        opend,
        sol_start if sol_start else "None",
        sol_end if sol_end else "None",
        sol_track_id,
        track_start if track_start else "None",
        track_end if track_end else "None"
    ])
    return BASE_URI + "tracks/" + sha1_encrypt(concat)


# ------------------------------------------------
# SOLTunnel
# ------------------------------------------------
def make_sol_tunnel_uri(lineid, sol_start, sol_end, sol_track_id, track_start, track_end,
                        tunnel_id, tunnel_start_lon, tunnel_start_lat, tunnel_end_lon, tunnel_end_lat):
    """
    {SOLineIdentification}+{ValidityDateStart}+{ValidityDateEnd}+{SOLTrackIdentification}+
    {ValidityDateStart}+{ValidityDateEnd}+{SOLTunnelIdentification}+
    {SOLTunnelStart_Longitude}{SOLTunnelStart_Latitude}+{SOLTunnelEnd_Longitude}{SOLTunnelEnd_Latitude}
    """
    concat = "/".join([
        lineid,
        sol_start if sol_start else "None",
        sol_end if sol_end else "None",
        sol_track_id,
        track_start if track_start else "None",
        track_end if track_end else "None",
        tunnel_id,
        f"{tunnel_start_lon}{tunnel_start_lat}",
        f"{tunnel_end_lon}{tunnel_end_lat}"
    ])
    return BASE_URI + "tunnels/" + sha1_encrypt(concat)


# ------------------------------------------------
# Example usage
# ------------------------------------------------
if __name__ == "__main__":
    # OperationalPoint
    print("OperationalPoint:", make_operational_point_uri("EU00001", "90", "2025-04-09", "2025-12-31"))

    # Border OperationalPoint
    print("OperationalPoint (Border):", make_operational_point_uri("EU00002", "91", "2025-01-01", "2025-12-31", country="NL", border=True))

    # OPTrack
    print("OPTrack:", make_optrack_uri("EU00001", "90", "2025-04-09", "2025-12-31", "DJ", "2025-04-09", "2025-12-31"))

    # OPTrackTunnel
    print("OPTrackTunnel:", make_optrack_tunnel_uri("EU00001", "90", "2025-04-09", "2025-12-31",
                                                   "TR1", "2025-04-09", "2025-12-31",
                                                   "TUN1", "2025-04-09", "2025-12-31"))

    # OPTrackPlatform
    print("OPTrackPlatform:", make_optrack_platform_uri("EU00001", "90", "2025-04-09", "2025-12-31",
                                                       "TR2", "2025-04-09", "2025-12-31",
                                                       "PLATF1", "2025-04-09", "2025-12-31"))

    # OPSiding
    print("OPSiding:", make_opsiding_uri("EU00001", "90", "2025-04-09", "2025-12-31",
                                         "S1", "2025-04-09", "2025-12-31"))

    # OPSidingTunnel
    print("OPSidingTunnel:", make_opsiding_tunnel_uri("EU00001", "90", "2025-04-09", "2025-12-31",
                                                     "SID1", "2025-04-09", "2025-12-31",
                                                     "SIDTUN1", "2025-04-09", "2025-12-31"))

    # SectionOfLine
    print("SectionOfLine:", make_section_of_line_uri("LINE123", "OPStart", "OPEnd",
                                                     "2025-04-09", "2025-12-31"))

    # SOLTrack
    print("SOLTrack:", make_soltrack_uri("LINE123", "OPStart", "OPEnd",
                                         "2025-04-09", "2025-12-31",
                                         "TRK1", "2025-04-09", "2025-12-31"))

    # SOLTunnel
    print("SOLTunnel:", make_sol_tunnel_uri("LINE123", "2025-04-09", "2025-12-31",
                                           "TRK2", "2025-04-09", "2025-12-31",
                                           "TUN1", "+10.123", "+45.456", "+10.999", "+45.999"))

