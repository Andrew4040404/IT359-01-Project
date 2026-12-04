#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: Wifi Analyzer
# Author: Max
# GNU Radio version: 3.10.12.0

from gnuradio import blocks
import pmt
from gnuradio import fft
from gnuradio.fft import window
from gnuradio import gr
from gnuradio.filter import firdes
import sys
import signal
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
from gnuradio import network
from gnuradio import pdu
import WRDF_Final_epy_block_0_0 as epy_block_0_0  # embedded python block
import WRDF_Final_epy_block_2 as epy_block_2  # embedded python block
import WRDF_Final_epy_block_2_0 as epy_block_2_0  # embedded python block
import WRDF_Final_epy_block_2_1 as epy_block_2_1  # embedded python block
import WRDF_Final_epy_block_2_2 as epy_block_2_2  # embedded python block
import ieee802_11
import osmosdr
import time
import threading




class WRDF_Final(gr.top_block):

    def __init__(self):
        gr.top_block.__init__(self, "Wifi Analyzer", catch_exceptions=True)
        self.flowgraph_started = threading.Event()

        ##################################################
        # Variables
        ##################################################
        self.variable = variable = 2e7

        ##################################################
        # Blocks
        ##################################################

        self.pdu_pdu_to_stream_x_0_2 = pdu.pdu_to_stream_c(pdu.EARLY_BURST_APPEND, 64)
        self.pdu_pdu_to_stream_x_0_1 = pdu.pdu_to_stream_c(pdu.EARLY_BURST_APPEND, 64)
        self.pdu_pdu_to_stream_x_0_0 = pdu.pdu_to_stream_c(pdu.EARLY_BURST_APPEND, 64)
        self.pdu_pdu_to_stream_x_0 = pdu.pdu_to_stream_c(pdu.EARLY_BURST_APPEND, 64)
        self.osmosdr_source_0 = osmosdr.source(
            args="numchan=" + str(1) + " " + 'hackrf=0,nchan=1'
        )
        self.osmosdr_source_0.set_clock_source('internal', 0)
        self.osmosdr_source_0.set_time_unknown_pps(osmosdr.time_spec_t())
        self.osmosdr_source_0.set_sample_rate(2e7)
        self.osmosdr_source_0.set_center_freq(2.412e9, 0)
        self.osmosdr_source_0.set_freq_corr(0, 0)
        self.osmosdr_source_0.set_dc_offset_mode(0, 0)
        self.osmosdr_source_0.set_iq_balance_mode(0, 0)
        self.osmosdr_source_0.set_gain_mode(False, 0)
        self.osmosdr_source_0.set_gain(0, 0)
        self.osmosdr_source_0.set_if_gain(40, 0)
        self.osmosdr_source_0.set_bb_gain(38, 0)
        self.osmosdr_source_0.set_antenna('', 0)
        self.osmosdr_source_0.set_bandwidth(2e7, 0)
        self.network_tuntap_pdu_0_2 = network.tuntap_pdu('tap3', 10000, False)
        self.network_tuntap_pdu_0_1 = network.tuntap_pdu('tap2', 10000, False)
        self.network_tuntap_pdu_0_0 = network.tuntap_pdu('tap4', 10000, False)
        self.network_tuntap_pdu_0 = network.tuntap_pdu('tap1', 10000, False)
        self.ieee802_11_sync_short_0_2 = ieee802_11.sync_short(560, 2, False, False)
        self.ieee802_11_sync_short_0_1 = ieee802_11.sync_short(560, 2, False, False)
        self.ieee802_11_sync_short_0_0 = ieee802_11.sync_short(560, 2, False, False)
        self.ieee802_11_sync_short_0 = ieee802_11.sync_short(560, 2, False, False)
        self.ieee802_11_sync_long_0_2 = ieee802_11.sync_long(320, False, False)
        self.ieee802_11_sync_long_0_1 = ieee802_11.sync_long(320, False, False)
        self.ieee802_11_sync_long_0_0 = ieee802_11.sync_long(320, False, False)
        self.ieee802_11_sync_long_0 = ieee802_11.sync_long(320, False, False)
        self.ieee802_11_parse_mac_0_2 = ieee802_11.parse_mac(True, True)
        self.ieee802_11_parse_mac_0_1 = ieee802_11.parse_mac(True, True)
        self.ieee802_11_parse_mac_0_0 = ieee802_11.parse_mac(True, True)
        self.ieee802_11_parse_mac_0 = ieee802_11.parse_mac(True, True)
        self.ieee802_11_frame_equalizer_0_2 = ieee802_11.frame_equalizer(ieee802_11.LS, 2.412e9, 20e6, False, False)
        self.ieee802_11_frame_equalizer_0_1 = ieee802_11.frame_equalizer(ieee802_11.LS, 2.412e9, 20e6, False, False)
        self.ieee802_11_frame_equalizer_0_0 = ieee802_11.frame_equalizer(ieee802_11.LS, 2.412e9, 20e6, False, False)
        self.ieee802_11_frame_equalizer_0 = ieee802_11.frame_equalizer(ieee802_11.LS, 2.412e9, 20e6, False, False)
        self.ieee802_11_decode_mac_0_2 = ieee802_11.decode_mac(True, True)
        self.ieee802_11_decode_mac_0_1 = ieee802_11.decode_mac(True, True)
        self.ieee802_11_decode_mac_0_0 = ieee802_11.decode_mac(True, True)
        self.ieee802_11_decode_mac_0 = ieee802_11.decode_mac(True, True)
        self.fft_vxx_0_2 = fft.fft_vcc(64, True, window.rectangular(64), True, 1)
        self.fft_vxx_0_1 = fft.fft_vcc(64, True, window.rectangular(64), True, 1)
        self.fft_vxx_0_0 = fft.fft_vcc(64, True, window.rectangular(64), True, 1)
        self.fft_vxx_0 = fft.fft_vcc(64, True, window.rectangular(64), True, 1)
        self.epy_block_2_2 = epy_block_2_2.blk()
        self.epy_block_2_1 = epy_block_2_1.blk()
        self.epy_block_2_0 = epy_block_2_0.blk()
        self.epy_block_2 = epy_block_2.blk()
        self.epy_block_0_0 = epy_block_0_0.blk()
        self.blocks_vector_to_stream_0_2 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, 100000)
        self.blocks_vector_to_stream_0_1 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, 100000)
        self.blocks_vector_to_stream_0_0 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, 100000)
        self.blocks_vector_to_stream_0 = blocks.vector_to_stream(gr.sizeof_gr_complex*1, 100000)
        self.blocks_tags_strobe_0 = blocks.tags_strobe(gr.sizeof_gr_complex*1, pmt.intern("0"), 1000, pmt.intern("rssi"))
        self.blocks_tag_share_0_2 = blocks.tag_share(gr.sizeof_gr_complex, gr.sizeof_float, 1)
        self.blocks_tag_share_0_1 = blocks.tag_share(gr.sizeof_gr_complex, gr.sizeof_float, 1)
        self.blocks_tag_share_0_0 = blocks.tag_share(gr.sizeof_gr_complex, gr.sizeof_float, 1)
        self.blocks_tag_share_0 = blocks.tag_share(gr.sizeof_gr_complex, gr.sizeof_float, 1)
        self.blocks_stream_to_vector_1 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, 100000)
        self.blocks_stream_to_vector_0_2 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, 64)
        self.blocks_stream_to_vector_0_1 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, 64)
        self.blocks_stream_to_vector_0_0 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, 64)
        self.blocks_stream_to_vector_0 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, 64)
        self.blocks_multiply_xx_0_2 = blocks.multiply_vcc(1)
        self.blocks_multiply_xx_0_1 = blocks.multiply_vcc(1)
        self.blocks_multiply_xx_0_0 = blocks.multiply_vcc(1)
        self.blocks_multiply_xx_0 = blocks.multiply_vcc(1)
        self.blocks_moving_average_xx_1_2 = blocks.moving_average_cc(48, 1, 4000, 1)
        self.blocks_moving_average_xx_1_1 = blocks.moving_average_cc(48, 1, 4000, 1)
        self.blocks_moving_average_xx_1_0 = blocks.moving_average_cc(48, 1, 4000, 1)
        self.blocks_moving_average_xx_1 = blocks.moving_average_cc(48, 1, 4000, 1)
        self.blocks_moving_average_xx_0_2 = blocks.moving_average_ff(64, 1, 4000, 1)
        self.blocks_moving_average_xx_0_1 = blocks.moving_average_ff(64, 1, 4000, 1)
        self.blocks_moving_average_xx_0_0 = blocks.moving_average_ff(64, 1, 4000, 1)
        self.blocks_moving_average_xx_0 = blocks.moving_average_ff(64, 1, 4000, 1)
        self.blocks_file_sink_0_2 = blocks.file_sink(gr.sizeof_gr_complex*1, '/media/max/External/Packet Capture/Antenna2.pcap', False)
        self.blocks_file_sink_0_2.set_unbuffered(True)
        self.blocks_file_sink_0_1 = blocks.file_sink(gr.sizeof_gr_complex*1, '/media/max/External/Packet Capture/Antenna4.pcap', False)
        self.blocks_file_sink_0_1.set_unbuffered(True)
        self.blocks_file_sink_0_0 = blocks.file_sink(gr.sizeof_gr_complex*1, '/media/max/External/Packet Capture/Antenna3.pcap', False)
        self.blocks_file_sink_0_0.set_unbuffered(True)
        self.blocks_file_sink_0 = blocks.file_sink(gr.sizeof_gr_complex*1, '/media/max/External/Packet Capture/Antenna1.pcap', False)
        self.blocks_file_sink_0.set_unbuffered(True)
        self.blocks_divide_xx_0_2 = blocks.divide_ff(1)
        self.blocks_divide_xx_0_1 = blocks.divide_ff(1)
        self.blocks_divide_xx_0_0 = blocks.divide_ff(1)
        self.blocks_divide_xx_0 = blocks.divide_ff(1)
        self.blocks_delay_1_2 = blocks.delay(gr.sizeof_gr_complex*1, 320)
        self.blocks_delay_1_1 = blocks.delay(gr.sizeof_gr_complex*1, 320)
        self.blocks_delay_1_0 = blocks.delay(gr.sizeof_gr_complex*1, 320)
        self.blocks_delay_1 = blocks.delay(gr.sizeof_gr_complex*1, 320)
        self.blocks_delay_0_2 = blocks.delay(gr.sizeof_gr_complex*1, 16)
        self.blocks_delay_0_1 = blocks.delay(gr.sizeof_gr_complex*1, 16)
        self.blocks_delay_0_0 = blocks.delay(gr.sizeof_gr_complex*1, 16)
        self.blocks_delay_0 = blocks.delay(gr.sizeof_gr_complex*1, 16)
        self.blocks_deinterleave_0 = blocks.deinterleave(gr.sizeof_gr_complex*100000, 1)
        self.blocks_conjugate_cc_0_2 = blocks.conjugate_cc()
        self.blocks_conjugate_cc_0_1 = blocks.conjugate_cc()
        self.blocks_conjugate_cc_0_0 = blocks.conjugate_cc()
        self.blocks_conjugate_cc_0 = blocks.conjugate_cc()
        self.blocks_complex_to_mag_squared_0_2 = blocks.complex_to_mag_squared(1)
        self.blocks_complex_to_mag_squared_0_1 = blocks.complex_to_mag_squared(1)
        self.blocks_complex_to_mag_squared_0_0 = blocks.complex_to_mag_squared(1)
        self.blocks_complex_to_mag_squared_0 = blocks.complex_to_mag_squared(1)
        self.blocks_complex_to_mag_0_2 = blocks.complex_to_mag(1)
        self.blocks_complex_to_mag_0_1 = blocks.complex_to_mag(1)
        self.blocks_complex_to_mag_0_0 = blocks.complex_to_mag(1)
        self.blocks_complex_to_mag_0 = blocks.complex_to_mag(1)
        self.blocks_add_xx_0 = blocks.add_vcc(1)


        ##################################################
        # Connections
        ##################################################
        self.msg_connect((self.ieee802_11_decode_mac_0, 'out'), (self.ieee802_11_parse_mac_0, 'in'))
        self.msg_connect((self.ieee802_11_decode_mac_0_0, 'out'), (self.ieee802_11_parse_mac_0_0, 'in'))
        self.msg_connect((self.ieee802_11_decode_mac_0_1, 'out'), (self.epy_block_0_0, 'pdus'))
        self.msg_connect((self.ieee802_11_decode_mac_0_1, 'out'), (self.ieee802_11_parse_mac_0_2, 'in'))
        self.msg_connect((self.ieee802_11_decode_mac_0_2, 'out'), (self.ieee802_11_parse_mac_0_1, 'in'))
        self.msg_connect((self.ieee802_11_parse_mac_0, 'out'), (self.network_tuntap_pdu_0, 'pdus'))
        self.msg_connect((self.ieee802_11_parse_mac_0, 'out'), (self.pdu_pdu_to_stream_x_0_1, 'pdus'))
        self.msg_connect((self.ieee802_11_parse_mac_0_0, 'out'), (self.network_tuntap_pdu_0_1, 'pdus'))
        self.msg_connect((self.ieee802_11_parse_mac_0_0, 'out'), (self.pdu_pdu_to_stream_x_0, 'pdus'))
        self.msg_connect((self.ieee802_11_parse_mac_0_1, 'out'), (self.network_tuntap_pdu_0_0, 'pdus'))
        self.msg_connect((self.ieee802_11_parse_mac_0_1, 'out'), (self.pdu_pdu_to_stream_x_0_0, 'pdus'))
        self.msg_connect((self.ieee802_11_parse_mac_0_2, 'out'), (self.network_tuntap_pdu_0_2, 'pdus'))
        self.msg_connect((self.ieee802_11_parse_mac_0_2, 'out'), (self.pdu_pdu_to_stream_x_0_2, 'pdus'))
        self.connect((self.blocks_add_xx_0, 0), (self.blocks_stream_to_vector_1, 0))
        self.connect((self.blocks_complex_to_mag_0, 0), (self.blocks_divide_xx_0, 0))
        self.connect((self.blocks_complex_to_mag_0, 0), (self.epy_block_2, 0))
        self.connect((self.blocks_complex_to_mag_0_0, 0), (self.blocks_divide_xx_0_0, 0))
        self.connect((self.blocks_complex_to_mag_0_0, 0), (self.epy_block_2_0, 0))
        self.connect((self.blocks_complex_to_mag_0_1, 0), (self.blocks_divide_xx_0_1, 0))
        self.connect((self.blocks_complex_to_mag_0_1, 0), (self.epy_block_2_1, 0))
        self.connect((self.blocks_complex_to_mag_0_2, 0), (self.blocks_divide_xx_0_2, 0))
        self.connect((self.blocks_complex_to_mag_0_2, 0), (self.epy_block_2_2, 0))
        self.connect((self.blocks_complex_to_mag_squared_0, 0), (self.blocks_moving_average_xx_0, 0))
        self.connect((self.blocks_complex_to_mag_squared_0_0, 0), (self.blocks_moving_average_xx_0_0, 0))
        self.connect((self.blocks_complex_to_mag_squared_0_1, 0), (self.blocks_moving_average_xx_0_1, 0))
        self.connect((self.blocks_complex_to_mag_squared_0_2, 0), (self.blocks_moving_average_xx_0_2, 0))
        self.connect((self.blocks_conjugate_cc_0, 0), (self.blocks_multiply_xx_0, 1))
        self.connect((self.blocks_conjugate_cc_0_0, 0), (self.blocks_multiply_xx_0_0, 1))
        self.connect((self.blocks_conjugate_cc_0_1, 0), (self.blocks_multiply_xx_0_1, 1))
        self.connect((self.blocks_conjugate_cc_0_2, 0), (self.blocks_multiply_xx_0_2, 1))
        self.connect((self.blocks_deinterleave_0, 0), (self.blocks_vector_to_stream_0, 0))
        self.connect((self.blocks_deinterleave_0, 1), (self.blocks_vector_to_stream_0_0, 0))
        self.connect((self.blocks_deinterleave_0, 2), (self.blocks_vector_to_stream_0_1, 0))
        self.connect((self.blocks_deinterleave_0, 3), (self.blocks_vector_to_stream_0_2, 0))
        self.connect((self.blocks_delay_0, 0), (self.blocks_conjugate_cc_0, 0))
        self.connect((self.blocks_delay_0, 0), (self.ieee802_11_sync_short_0, 0))
        self.connect((self.blocks_delay_0_0, 0), (self.blocks_conjugate_cc_0_0, 0))
        self.connect((self.blocks_delay_0_0, 0), (self.ieee802_11_sync_short_0_0, 0))
        self.connect((self.blocks_delay_0_1, 0), (self.blocks_conjugate_cc_0_1, 0))
        self.connect((self.blocks_delay_0_1, 0), (self.ieee802_11_sync_short_0_1, 0))
        self.connect((self.blocks_delay_0_2, 0), (self.blocks_conjugate_cc_0_2, 0))
        self.connect((self.blocks_delay_0_2, 0), (self.ieee802_11_sync_short_0_2, 0))
        self.connect((self.blocks_delay_1, 0), (self.ieee802_11_sync_long_0, 1))
        self.connect((self.blocks_delay_1_0, 0), (self.ieee802_11_sync_long_0_0, 1))
        self.connect((self.blocks_delay_1_1, 0), (self.ieee802_11_sync_long_0_1, 1))
        self.connect((self.blocks_delay_1_2, 0), (self.ieee802_11_sync_long_0_2, 1))
        self.connect((self.blocks_divide_xx_0, 0), (self.ieee802_11_sync_short_0, 2))
        self.connect((self.blocks_divide_xx_0_0, 0), (self.ieee802_11_sync_short_0_0, 2))
        self.connect((self.blocks_divide_xx_0_1, 0), (self.ieee802_11_sync_short_0_1, 2))
        self.connect((self.blocks_divide_xx_0_2, 0), (self.ieee802_11_sync_short_0_2, 2))
        self.connect((self.blocks_moving_average_xx_0, 0), (self.blocks_divide_xx_0, 1))
        self.connect((self.blocks_moving_average_xx_0_0, 0), (self.blocks_divide_xx_0_0, 1))
        self.connect((self.blocks_moving_average_xx_0_1, 0), (self.blocks_divide_xx_0_1, 1))
        self.connect((self.blocks_moving_average_xx_0_2, 0), (self.blocks_divide_xx_0_2, 1))
        self.connect((self.blocks_moving_average_xx_1, 0), (self.blocks_complex_to_mag_0, 0))
        self.connect((self.blocks_moving_average_xx_1, 0), (self.blocks_tag_share_0, 0))
        self.connect((self.blocks_moving_average_xx_1_0, 0), (self.blocks_complex_to_mag_0_0, 0))
        self.connect((self.blocks_moving_average_xx_1_0, 0), (self.blocks_tag_share_0_0, 0))
        self.connect((self.blocks_moving_average_xx_1_1, 0), (self.blocks_complex_to_mag_0_1, 0))
        self.connect((self.blocks_moving_average_xx_1_1, 0), (self.blocks_tag_share_0_1, 0))
        self.connect((self.blocks_moving_average_xx_1_2, 0), (self.blocks_complex_to_mag_0_2, 0))
        self.connect((self.blocks_moving_average_xx_1_2, 0), (self.blocks_tag_share_0_2, 0))
        self.connect((self.blocks_multiply_xx_0, 0), (self.blocks_moving_average_xx_1, 0))
        self.connect((self.blocks_multiply_xx_0_0, 0), (self.blocks_moving_average_xx_1_0, 0))
        self.connect((self.blocks_multiply_xx_0_1, 0), (self.blocks_moving_average_xx_1_1, 0))
        self.connect((self.blocks_multiply_xx_0_2, 0), (self.blocks_moving_average_xx_1_2, 0))
        self.connect((self.blocks_stream_to_vector_0, 0), (self.fft_vxx_0, 0))
        self.connect((self.blocks_stream_to_vector_0_0, 0), (self.fft_vxx_0_0, 0))
        self.connect((self.blocks_stream_to_vector_0_1, 0), (self.fft_vxx_0_1, 0))
        self.connect((self.blocks_stream_to_vector_0_2, 0), (self.fft_vxx_0_2, 0))
        self.connect((self.blocks_stream_to_vector_1, 0), (self.blocks_deinterleave_0, 0))
        self.connect((self.blocks_tag_share_0, 0), (self.ieee802_11_sync_short_0, 1))
        self.connect((self.blocks_tag_share_0_0, 0), (self.ieee802_11_sync_short_0_0, 1))
        self.connect((self.blocks_tag_share_0_1, 0), (self.ieee802_11_sync_short_0_1, 1))
        self.connect((self.blocks_tag_share_0_2, 0), (self.ieee802_11_sync_short_0_2, 1))
        self.connect((self.blocks_tags_strobe_0, 0), (self.blocks_add_xx_0, 1))
        self.connect((self.blocks_vector_to_stream_0, 0), (self.blocks_complex_to_mag_squared_0, 0))
        self.connect((self.blocks_vector_to_stream_0, 0), (self.blocks_delay_0, 0))
        self.connect((self.blocks_vector_to_stream_0, 0), (self.blocks_multiply_xx_0, 0))
        self.connect((self.blocks_vector_to_stream_0_0, 0), (self.blocks_complex_to_mag_squared_0_0, 0))
        self.connect((self.blocks_vector_to_stream_0_0, 0), (self.blocks_delay_0_0, 0))
        self.connect((self.blocks_vector_to_stream_0_0, 0), (self.blocks_multiply_xx_0_0, 0))
        self.connect((self.blocks_vector_to_stream_0_1, 0), (self.blocks_complex_to_mag_squared_0_1, 0))
        self.connect((self.blocks_vector_to_stream_0_1, 0), (self.blocks_delay_0_1, 0))
        self.connect((self.blocks_vector_to_stream_0_1, 0), (self.blocks_multiply_xx_0_1, 0))
        self.connect((self.blocks_vector_to_stream_0_2, 0), (self.blocks_complex_to_mag_squared_0_2, 0))
        self.connect((self.blocks_vector_to_stream_0_2, 0), (self.blocks_delay_0_2, 0))
        self.connect((self.blocks_vector_to_stream_0_2, 0), (self.blocks_multiply_xx_0_2, 0))
        self.connect((self.epy_block_2, 0), (self.blocks_tag_share_0, 1))
        self.connect((self.epy_block_2_0, 0), (self.blocks_tag_share_0_0, 1))
        self.connect((self.epy_block_2_1, 0), (self.blocks_tag_share_0_1, 1))
        self.connect((self.epy_block_2_2, 0), (self.blocks_tag_share_0_2, 1))
        self.connect((self.fft_vxx_0, 0), (self.ieee802_11_frame_equalizer_0, 0))
        self.connect((self.fft_vxx_0_0, 0), (self.ieee802_11_frame_equalizer_0_0, 0))
        self.connect((self.fft_vxx_0_1, 0), (self.ieee802_11_frame_equalizer_0_1, 0))
        self.connect((self.fft_vxx_0_2, 0), (self.ieee802_11_frame_equalizer_0_2, 0))
        self.connect((self.ieee802_11_frame_equalizer_0, 0), (self.ieee802_11_decode_mac_0, 0))
        self.connect((self.ieee802_11_frame_equalizer_0_0, 0), (self.ieee802_11_decode_mac_0_0, 0))
        self.connect((self.ieee802_11_frame_equalizer_0_1, 0), (self.ieee802_11_decode_mac_0_1, 0))
        self.connect((self.ieee802_11_frame_equalizer_0_2, 0), (self.ieee802_11_decode_mac_0_2, 0))
        self.connect((self.ieee802_11_sync_long_0, 0), (self.blocks_stream_to_vector_0, 0))
        self.connect((self.ieee802_11_sync_long_0_0, 0), (self.blocks_stream_to_vector_0_0, 0))
        self.connect((self.ieee802_11_sync_long_0_1, 0), (self.blocks_stream_to_vector_0_1, 0))
        self.connect((self.ieee802_11_sync_long_0_2, 0), (self.blocks_stream_to_vector_0_2, 0))
        self.connect((self.ieee802_11_sync_short_0, 0), (self.blocks_delay_1, 0))
        self.connect((self.ieee802_11_sync_short_0, 0), (self.ieee802_11_sync_long_0, 0))
        self.connect((self.ieee802_11_sync_short_0_0, 0), (self.blocks_delay_1_0, 0))
        self.connect((self.ieee802_11_sync_short_0_0, 0), (self.ieee802_11_sync_long_0_0, 0))
        self.connect((self.ieee802_11_sync_short_0_1, 0), (self.blocks_delay_1_1, 0))
        self.connect((self.ieee802_11_sync_short_0_1, 0), (self.ieee802_11_sync_long_0_1, 0))
        self.connect((self.ieee802_11_sync_short_0_2, 0), (self.blocks_delay_1_2, 0))
        self.connect((self.ieee802_11_sync_short_0_2, 0), (self.ieee802_11_sync_long_0_2, 0))
        self.connect((self.osmosdr_source_0, 0), (self.blocks_add_xx_0, 0))
        self.connect((self.pdu_pdu_to_stream_x_0, 0), (self.blocks_file_sink_0_2, 0))
        self.connect((self.pdu_pdu_to_stream_x_0_0, 0), (self.blocks_file_sink_0_1, 0))
        self.connect((self.pdu_pdu_to_stream_x_0_1, 0), (self.blocks_file_sink_0, 0))
        self.connect((self.pdu_pdu_to_stream_x_0_2, 0), (self.blocks_file_sink_0_0, 0))


    def get_variable(self):
        return self.variable

    def set_variable(self, variable):
        self.variable = variable




def main(top_block_cls=WRDF_Final, options=None):
    tb = top_block_cls()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        sys.exit(0)

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    tb.start(4)
    tb.flowgraph_started.set()

    try:
        input('Press Enter to quit: ')
    except EOFError:
        pass
    tb.stop()
    tb.wait()


if __name__ == '__main__':
    main()
