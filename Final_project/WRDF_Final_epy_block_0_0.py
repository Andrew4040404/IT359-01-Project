import numpy as np
import pmt
from gnuradio import gr


class blk(gr.basic_block):

    def __init__(self):
        gr.basic_block.__init__(
            self,
            name="Radiotap Injector",
            in_sig=None,
            out_sig=None,
        )
        self.message_port_register_in(pmt.intern("pdus"))
        self.message_port_register_out(pmt.intern("pdus"))
        self.set_msg_handler(pmt.intern("pdus"), self.handle_msg)

    def handle_msg(self, msg):
        meta = pmt.car(msg)
        payload = pmt.pmt_to_python(pmt.cdr(msg))

        rssi = 0
        if pmt.is_dict(meta):
            rssi_pmt = pmt.dict_ref(meta, pmt.intern("rssi"), pmt.PMT_NIL)
            if not pmt.equal(rssi_pmt, pmt.PMT_NIL):
                try:
                    rssi = int(pmt.to_python(rssi_pmt))
                except (ValueError, TypeError):
                    pass

        hdr_len = 12
        pkt_len = hdr_len + len(payload)
        header = bytearray(
            [
                0x00,
                0x00,
                hdr_len & 0xFF,
                (hdr_len >> 8) & 0xFF,
                0x00,
                0x20,
                0x00,
                0x00,
                0x00,
                0x00,
                rssi & 0xFF,
                0x00,
            ]
        )
        out_bytes = bytes(header + payload)
        u8_vector = pmt.init_u8vector(len(out_bytes), list(out_bytes))

        out_meta = meta if pmt.is_dict(meta) else pmt.make_dict()
        out_meta = pmt.dict_add(
            out_meta,
            pmt.intern("packet_len"),
            pmt.from_long(len(out_bytes)),
        )

        out_pdu = pmt.cons(out_meta, u8_vector)
        self.message_port_pub(pmt.intern("pdus"), out_pdu)