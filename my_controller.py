from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

mac_to_port = {}

def _handle_PacketIn(event):
    packet = event.parsed
    dpid = event.dpid

    log.info("PACKET_IN received from switch %s", dpid)

    if dpid not in mac_to_port:
        mac_to_port[dpid] = {}

    # Learn MAC
    mac_to_port[dpid][packet.src] = event.port

    # Decide output port
    if packet.dst in mac_to_port[dpid]:
        out_port = mac_to_port[dpid][packet.dst]
        log.info("Forwarding via learned port")
    else:
        out_port = of.OFPP_FLOOD
        log.info("Flooding packet")

    # Send packet
    msg = of.ofp_packet_out()
    msg.data = event.ofp
    msg.actions.append(of.ofp_action_output(port=out_port))
    event.connection.send(msg)

def launch():
    log.info("FINAL SDN CONTROLLER RUNNING")
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
