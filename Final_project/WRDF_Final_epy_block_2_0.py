import numpy as np
from gnuradio import gr
import pmt


class blk(gr.sync_block):
    def __init__(self):
        gr.sync_block.__init__(
            self,
            name='RSSI Tag Inserter',
            in_sig=[np.float32],
            out_sig=[np.float32]
        )

    def work(self, input_items, output_items):
        in0 = input_items[0]
        out0 = output_items[0]
        n = len(in0)
        nitems = self.nitems_written(0)
        key = pmt.intern("RSSI")

        for i in range(n):
            out0[i] = in0[i]
            self.add_item_tag(0, nitems + i, key, pmt.from_float(float(in0[i])))

        return n