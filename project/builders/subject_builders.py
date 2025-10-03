from rdflib import URIRef
from config import ERA
from hash_rules import (
    make_operational_point_uri,
    make_optrack_uri,
    make_optrack_tunnel_uri,
    make_optrack_platform_uri,
    make_opsiding_uri,
    make_opsiding_tunnel_uri,
    make_section_of_line_uri,
    make_soltrack_uri,
    make_sol_tunnel_uri,
)


def make_subject_uri_for_class(elem, parent_ctx):
    """
    Create a subject URI (as rdflib.URIRef) for known classes using hash_rules.
    parent_ctx carries data extracted from parent class instance (if needed).
    """
    tag = elem.tag

    # -----------------------------
    # OperationalPoint
    # -----------------------------
    if tag == "OperationalPoint":
        uopid = elem.find("UniqueOPID").get("Value")
        optype = elem.find("OPType").get("Value")
        start = elem.get("ValidityDateStart")
        end = elem.get("ValidityDateEnd")
        return URIRef(make_operational_point_uri(uopid, optype, start, end)), {
            "uopid": uopid, "optype": optype, "op_start": start, "op_end": end
        }

    # -----------------------------
    # OPTrack
    # -----------------------------
    if tag == "OPTrack":
        if parent_ctx and all(k in parent_ctx for k in ("uopid", "optype", "op_start", "op_end")):
            uopid = parent_ctx["uopid"]
            optype = parent_ctx["optype"]
            op_start = parent_ctx["op_start"]
            op_end = parent_ctx["op_end"]
        else:
            uopid, optype, op_start, op_end = "UNK", "UNK", None, None

        tid = elem.find("OPTrackIdentification").get("Value")
        tstart = elem.get("ValidityDateStart")
        tend = elem.get("ValidityDateEnd")
        return URIRef(make_optrack_uri(uopid, optype, op_start, op_end, tid, tstart, tend)), {
            "uopid": uopid, "optype": optype, "op_start": op_start, "op_end": op_end,
            "track_id": tid, "track_start": tstart, "track_end": tend
        }

    # -----------------------------
    # OPTrackTunnel
    # -----------------------------
    if tag == "OPTrackTunnel":
        if parent_ctx and all(k in parent_ctx for k in ("uopid", "optype", "op_start", "op_end", "track_id", "track_start", "track_end")):
            uopid = parent_ctx["uopid"]
            optype = parent_ctx["optype"]
            op_start = parent_ctx["op_start"]
            op_end = parent_ctx["op_end"]
            trackid = parent_ctx["track_id"]
            track_start = parent_ctx["track_start"]
            track_end = parent_ctx["track_end"]
        else:
            uopid, optype, op_start, op_end, trackid, track_start, track_end = "UNK", "UNK", None, None, "UNK", None, None

        tid_el = elem.find("OPTrackTunnelIdentification")
        tunnelid = tid_el.get("Value") if tid_el is not None else "UNKNOWN_TUNNEL"
        tstart = elem.get("ValidityDateStart")
        tend = elem.get("ValidityDateEnd")

        return URIRef(make_optrack_tunnel_uri(
            uopid, optype, op_start, op_end,
            trackid, track_start, track_end,
            tunnelid, tstart, tend
        )), {
            "uopid": uopid, "optype": optype, "op_start": op_start, "op_end": op_end,
            "track_id": trackid, "track_start": track_start, "track_end": track_end,
            "tunnel_id": tunnelid, "tunnel_start": tstart, "tunnel_end": tend
        }

    # -----------------------------
    # OPTrackPlatform
    # -----------------------------
    if tag == "OPTrackPlatform":
        if parent_ctx and all(k in parent_ctx for k in ("uopid", "optype", "op_start", "op_end", "track_id", "track_start", "track_end")):
            uopid = parent_ctx["uopid"]
            optype = parent_ctx["optype"]
            op_start = parent_ctx["op_start"]
            op_end = parent_ctx["op_end"]
            trackid = parent_ctx["track_id"]
            track_start = parent_ctx["track_start"]
            track_end = parent_ctx["track_end"]
        else:
            uopid, optype, op_start, op_end, trackid, track_start, track_end = "UNK", "UNK", None, None, "UNK", None, None

        pid_el = elem.find("OPTrackPlatformIdentification")
        platformid = pid_el.get("Value") if pid_el is not None else "UNKNOWN_PLATFORM"
        pstart = elem.get("ValidityDateStart")
        pend = elem.get("ValidityDateEnd")

        return URIRef(make_optrack_platform_uri(
            uopid, optype, op_start, op_end,
            trackid, track_start, track_end,
            platformid, pstart, pend
        )), {
            "uopid": uopid, "optype": optype, "op_start": op_start, "op_end": op_end,
            "track_id": trackid, "track_start": track_start, "track_end": track_end,
            "platform_id": platformid, "platform_start": pstart, "platform_end": pend
        }

    # -----------------------------
    # OPSiding
    # -----------------------------
    if tag == "OPSiding":
        if parent_ctx and all(k in parent_ctx for k in ("uopid", "optype", "op_start", "op_end")):
            uopid = parent_ctx["uopid"]
            optype = parent_ctx["optype"]
            op_start = parent_ctx["op_start"]
            op_end = parent_ctx["op_end"]
        else:
            uopid, optype, op_start, op_end = "UNK", "UNK", None, None

        siding_id_el = elem.find("OPSidingIdentification")
        siding_id = siding_id_el.get("Value") if siding_id_el is not None else "UNKNOWN_SIDING"
        s_start = elem.get("ValidityDateStart")
        s_end = elem.get("ValidityDateEnd")

        return URIRef(make_opsiding_uri(uopid, optype, op_start, op_end, siding_id, s_start, s_end)), {
            "uopid": uopid, "optype": optype, "op_start": op_start, "op_end": op_end,
            "siding_id": siding_id, "siding_start": s_start, "siding_end": s_end
        }

    # -----------------------------
    # OPSidingTunnel
    # -----------------------------
    if tag == "OPSidingTunnel":
        if parent_ctx and all(k in parent_ctx for k in ("uopid", "optype", "op_start", "op_end", "siding_id", "siding_start", "siding_end")):
            uopid = parent_ctx["uopid"]
            optype = parent_ctx["optype"]
            op_start = parent_ctx["op_start"]
            op_end = parent_ctx["op_end"]
            siding_id = parent_ctx["siding_id"]
            siding_start = parent_ctx["siding_start"]
            siding_end = parent_ctx["siding_end"]
        else:
            uopid, optype, op_start, op_end, siding_id, siding_start, siding_end = "UNK", "UNK", None, None, "UNK", None, None

        tid_el = elem.find("OPSidingTunnelIdentification")
        tunnelid = tid_el.get("Value") if tid_el is not None else "UNKNOWN_SIDING_TUNNEL"
        tstart = elem.get("ValidityDateStart")
        tend = elem.get("ValidityDateEnd")

        return URIRef(make_opsiding_tunnel_uri(
            uopid, optype, op_start, op_end,
            siding_id, siding_start, siding_end,
            tunnelid, tstart, tend
        )), {
            "uopid": uopid, "optype": optype, "op_start": op_start, "op_end": op_end,
            "siding_id": siding_id, "siding_start": siding_start, "siding_end": siding_end,
            "tunnel_id": tunnelid, "tunnel_start": tstart, "tunnel_end": tend
        }

    # -----------------------------
    # SectionOfLine
    # -----------------------------
    if tag == "SectionOfLine":
        solid = elem.find("SOLLineIdentification").get("Value")
        startop = elem.find("SOLOPStart").get("Value")
        endop = elem.find("SOLOPEnd").get("Value")
        start = elem.get("ValidityDateStart")
        end = elem.get("ValidityDateEnd")
        return URIRef(make_section_of_line_uri(solid, startop, endop, start, end)), {
            "solid": solid, "sol_start": start, "sol_end": end,
            "sol_op_start": startop, "sol_op_end": endop
        }

    # -----------------------------
    # SOLTrack
    # -----------------------------
    if tag == "SOLTrack":
        if parent_ctx and all(k in parent_ctx for k in ("solid", "sol_op_start", "sol_op_end", "sol_start", "sol_end")):
            solid = parent_ctx["solid"]
            startop = parent_ctx["sol_op_start"]
            endop = parent_ctx["sol_op_end"]
            sol_start = parent_ctx["sol_start"]
            sol_end = parent_ctx["sol_end"]
        else:
            solid, startop, endop, sol_start, sol_end = "UNK", "UNK", "UNK", None, None

        tid = elem.find("SOLTrackIdentification").get("Value")
        tstart = elem.get("ValidityDateStart")
        tend = elem.get("ValidityDateEnd")
        return URIRef(make_soltrack_uri(solid, startop, endop, sol_start, sol_end, tid, tstart, tend)), {
            "solid": solid, "sol_start": sol_start, "sol_end": sol_end,
            "sol_op_start": startop, "sol_op_end": endop,
            "track_id": tid, "track_start": tstart, "track_end": tend
        }

    # -----------------------------
    # SOLTunnel
    # -----------------------------
    if tag == "SOLTunnel":
        if parent_ctx and all(k in parent_ctx for k in ("solid", "sol_start", "sol_end", "track_id", "track_start", "track_end")):
            solid = parent_ctx["solid"]
            sol_start = parent_ctx["sol_start"]
            sol_end = parent_ctx["sol_end"]
            trackid = parent_ctx["track_id"]
            track_start = parent_ctx["track_start"]
            track_end = parent_ctx["track_end"]
        else:
            solid, sol_start, sol_end, trackid, track_start, track_end = "UNK", None, None, "UNK", None, None

        tid_el = elem.find("SOLTunnelIdentification")
        tunnelid = tid_el.get("Value") if tid_el is not None else "UNKNOWN_SOL_TUNNEL"

        lon_start = elem.findtext("SOLTunnelStartLongitude", default="0.0")
        lat_start = elem.findtext("SOLTunnelStartLatitude", default="0.0")
        lon_end = elem.findtext("SOLTunnelEndLongitude", default="0.0")
        lat_end = elem.findtext("SOLTunnelEndLatitude", default="0.0")

        return URIRef(make_sol_tunnel_uri(
            solid, sol_start, sol_end,
            trackid, track_start, track_end,
            tunnelid, lon_start, lat_start, lon_end, lat_end
        )), {
            "solid": solid, "sol_start": sol_start, "sol_end": sol_end,
            "track_id": trackid, "track_start": track_start, "track_end": track_end,
            "tunnel_id": tunnelid,
            "tunnel_start_lon": lon_start, "tunnel_start_lat": lat_start,
            "tunnel_end_lon": lon_end, "tunnel_end_lat": lat_end
        }

    # -----------------------------
    # Fallback
    # -----------------------------
    fallback = f"{ERA}{tag}/{elem.get('ValidityDateStart','None')}_{elem.get('ValidityDateEnd','None')}"
    return URIRef(fallback), dict()
