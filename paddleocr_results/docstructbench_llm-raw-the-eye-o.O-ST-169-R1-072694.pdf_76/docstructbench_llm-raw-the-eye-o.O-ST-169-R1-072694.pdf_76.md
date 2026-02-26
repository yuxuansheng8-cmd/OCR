## Result Parameter Details 

## PeripheralControl Status 

The SMPC outputs the peripheral control status to the status register (SR) when the SMPCcontrol mode is used. Thestatus register(SR) is a registerthat can be read withoutregardforthe INTBACKcommand.However,whenthe register isread when the INTBACKcommand is not inuse,all bitsexcept theRESBbit will be undefined.





<table><tr><td>bit7</td><td colspan="8">bito</td></tr><tr><td>SR 1</td><td>PDL</td><td>NPE</td><td>RESB</td><td></td><td></td><td>P2MD1P2MD0P1MD1P1MD0</td><td></td><td></td></tr><tr><td>P1MD: Port1Mode</td><td colspan="8">00:15-byte mode (Returns peripheral data up to a maximum of15 bytes.) 01:255-byte mode (Returns peripheral data up to a maximumof255 bytes.) 10: Unused</td></tr><tr><td>P2MD:Port2Mode</td><td colspan="7">11:0-byte mode (Port is not accessed.) 00:15-byte mode (Returns peripheral dataup to a maximumof15bytes.) 01:255-byte mode (Returns peripheral dataup to a maximumof255bytes.) 10:Unused</td></tr><tr><td>RESB:</td><td colspan="7">11:0-byte mode (Port is not accessed.) ResetButtonStatus Bit O:Reset ButtonOFF 1: Reset ButtonON Reading without regard forINTBACKcommand is possible.(Shows</td></tr><tr><td>NPE: PDL:</td><td colspan="7">status for each V-BLANK-IN.) Remaining PeripheralExistenceBit O: No remaining data 1:Remaining data</td></tr><tr><td>bit7:</td><td colspan="7">Peripheral Data LocationBit 0: 2nd or above peripheral data 1: 1st peripheral data Always1</td></tr></table>

SEG Figure3.13 PeripheralControlStatus 