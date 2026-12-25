# -*- coding: utf-8 -*-
# Batch 1 — haeufigste Textzeilen aus V590 und BODAS
T = {
"J1939Tx Signal: Signal value is internally set out of configured data range. Signal is transmitted with minimum or maximum value.":
 "J1939Tx Signal: Der Signalwert liegt intern außerhalb des konfigurierten Datenbereichs. Das Signal wird mit Minimal- oder Maximalwert gesendet.",
"NotCfgd Input pin is not configured. Possible cause: Invalid parameter value was used with API configuration command.":
 "NotCfgd Eingangspin ist nicht konfiguriert. Mögliche Ursache: Ungültiger Parameterwert beim API-Konfigurationsbefehl verwendet.",
"NotCfgd Output pin is not configured. Possible cause: Invalid parameter value was used with API configuration command.":
 "NotCfgd Ausgangspin ist nicht konfiguriert. Mögliche Ursache: Ungültiger Parameterwert beim API-Konfigurationsbefehl verwendet.",
"Further reactions according FID (see FID's)": "Weitere Reaktionen gemäß FID (siehe FIDs)",
"Further reaction according FID (see FID's)": "Weitere Reaktion gemäß FID (siehe FIDs)",
"Further reactions according FIDs.": "Weitere Reaktionen gemäß FIDs.",
"According FID (see FID's)": "Gemäß FID (siehe FIDs)",
"Only according FID (see FID)": "Nur gemäß FID (siehe FID)",
"Only according FID (see FID's)": "Nur gemäß FID (siehe FIDs)",
"Only According FID (see FID's)": "Nur gemäß FID (siehe FIDs)",
"According to FIds": "Gemäß FIDs",
"According to FIDs": "Gemäß FIDs",
"None except FIDs": "Keine außer FIDs",
"None except FIDs.": "Keine außer FIDs.",
"None (Only via inhibit handler)": "Keine (nur über den Inhibit-Handler)",
"J1939Rx Signal: Signal not available, signal was never received or it is received with not available indicator.":
 "J1939Rx Signal: Signal nicht verfügbar. Es wurde nie empfangen oder kommt mit der Kennung „nicht verfügbar\" an.",
"J1939Rx Signal: Signal error detected, signal was received with error indicator.":
 "J1939Rx Signal: Signalfehler erkannt. Das Signal wurde mit Fehlerkennung empfangen.",
"J1939Rx Signal: Containing message is errorneous (e.g. timeout or checksum error).":
 "J1939Rx Signal: Die übertragende Botschaft ist fehlerhaft (z. B. Zeitüberschreitung oder Prüfsummenfehler).",
"J1939Rx Signal: Signal value is out of configured data range but not in error or not available indicator range.":
 "J1939Rx Signal: Der Signalwert liegt außerhalb des konfigurierten Datenbereichs, aber nicht im Bereich der Fehler- oder Nicht-verfügbar-Kennung.",
"J1939Rx Message: Databox data are invalid, J1939 message reception is aborted.":
 "J1939Rx Botschaft: Die Databox-Daten sind ungültig, der Empfang der J1939-Botschaft wird abgebrochen.",
"J1939Rx Message: Timeout occured.": "J1939Rx Botschaft: Zeitüberschreitung aufgetreten.",
"J1939Rx Message: Databox was not initialized. J1939 message cannot be received.":
 "J1939Rx Botschaft: Die Databox wurde nicht initialisiert. Die J1939-Botschaft kann nicht empfangen werden.",
"J1939Rx Message: Counter error detected.": "J1939Rx Botschaft: Zählerfehler erkannt.",
"J1939Rx Message: Unknown error during J1939 message reception detected.":
 "J1939Rx Botschaft: Unbekannter Fehler beim Empfang der J1939-Botschaft erkannt.",
"J1939Rx Message: Message overflow detected.": "J1939Rx Botschaft: Überlauf der Botschaft erkannt.",
"J1939Rx Message: Checksum error detected.": "J1939Rx Botschaft: Prüfsummenfehler erkannt.",
"J1939Rx Message: Average counter error detected. More than 50% of received counter values differ from expected counter values. Possible spoofing attack, J1939 message is not trustworthy.":
 "J1939Rx Botschaft: Durchschnittlicher Zählerfehler erkannt. Mehr als 50 % der empfangenen Zählerwerte weichen von den erwarteten ab. Möglicher Spoofing-Angriff, die J1939-Botschaft ist nicht vertrauenswürdig.",
"Input signal range check error.": "Bereichsprüfung des Eingangssignals fehlgeschlagen.",
"Input signal range check error": "Bereichsprüfung des Eingangssignals fehlgeschlagen",
"Parameter range check error.": "Bereichsprüfung des Parameters fehlgeschlagen.",
"Parameter range check error": "Bereichsprüfung des Parameters fehlgeschlagen",
"Particulate sensor defect": "Partikelsensor defekt",
"Particulate sensor": "Partikelsensor",
"Exchange particulate sensor": "Partikelsensor tauschen",
"Check wiring or replace sensor": "Verkabelung prüfen oder Sensor ersetzen",
"Check of wiring": "Verkabelung prüfen",
"Check wiring harness": "Kabelbaum prüfen",
"Check wiring.": "Verkabelung prüfen.",
"Wiring defect.": "Verkabelungsfehler.",
"Check sensor": "Sensor prüfen",
"Check Sensor": "Sensor prüfen",
"Check sensor and replace it, if necessary": "Sensor prüfen und bei Bedarf ersetzen",
"Check wiring and connectors for correct isolation / contact":
 "Verkabelung und Steckverbinder auf einwandfreie Isolierung und Kontaktgabe prüfen",
"1) clear memory with tester": "1) Fehlerspeicher mit dem Tester löschen",
"2) if performance limiter active: disable it with tester":
 "2) Falls der Performance Limiter aktiv ist: mit dem Tester deaktivieren",
"3) drive the vehicle ~20min in engine speed range >1600rpm with constant periods of ~5 sec and more than 5 motoring phases > 10sec (highest gear)":
 "3) Fahrzeug etwa 20 Minuten mit einer Drehzahl über 1600/min fahren, mit konstanten Phasen von jeweils etwa 5 Sekunden und mehr als 5 Schubphasen von über 10 Sekunden im höchsten Gang",
"4) check with \"OBD scan tool\" Service $01 (or Readiness state) that \"comprehensive components\" are \"ready\"":
 "4) Mit dem OBD-Scantool über Service $01 (bzw. den Readiness-Status) prüfen, ob die „comprehensive components\" auf „ready\" stehen",
"5) if not: repeat the procedure": "5) Falls nicht: Prozedur wiederholen",
"Note for EURO OBD application: this failure activates a Performance limitation due to legislation. Therefore after repair following procedure must be done, otherwise there is the risk that performance limiter gets active, although the failure is repaired:":
 "Hinweis für EURO-OBD-Anwendungen: Dieser Fehler löst gesetzlich vorgeschrieben eine Leistungsbegrenzung aus. Nach der Reparatur muss deshalb die folgende Prozedur durchgeführt werden, sonst besteht das Risiko, dass der Performance Limiter trotz behobenem Fehler wieder aktiv wird:",
"ECM internal failure": "Interner Fehler des Motorsteuergeräts",
"ECM internal failure or calibration error.": "Interner Fehler des Motorsteuergeräts oder Kalibrierfehler.",
"ECU internal failure or calibration error.": "Interner Fehler des Steuergeräts oder Kalibrierfehler.",
"ECU Internal": "Steuergerät intern",
"Replace ECM": "Motorsteuergerät ersetzen",
"Replace ECU": "Steuergerät ersetzen",
"Check ECU or correct calibration.": "Steuergerät prüfen oder Kalibrierung korrigieren.",
"Contact Help Desk": "Help Desk kontaktieren",
"Contact Helpdesk": "Helpdesk kontaktieren",
"BtwSt Signal voltage between valid states (for AID only). Possible cause: Short circuit or open load.":
 "BtwSt Signalspannung zwischen gültigen Zuständen (nur bei AID). Mögliche Ursache: Kurzschluss oder Leitungsunterbrechung.",
"Scb Signal voltage above threshold. Possible cause: Short circuit to higher potential (e.g. battery)":
 "Scb Signalspannung über dem Schwellwert. Mögliche Ursache: Kurzschluss nach Plus (z. B. Batterie)",
"Scg Signal voltage below threshold. Possible cause: Short circuit to ground.":
 "Scg Signalspannung unter dem Schwellwert. Mögliche Ursache: Kurzschluss nach Masse.",
"Scg Output voltage below threshold. Possible cause: Short circuit to ground.":
 "Scg Ausgangsspannung unter dem Schwellwert. Mögliche Ursache: Kurzschluss nach Masse.",
"SafoutHs1Deactvd High side 1 is deactivated by API Possible cause: Short circuit to GND at HS1.":
 "SafoutHs1Deactvd High-Side 1 wurde über die API deaktiviert. Mögliche Ursache: Kurzschluss nach Masse an HS1.",
"SafoutHs1Scg Short circuit to ground at HS1.": "SafoutHs1Scg Kurzschluss nach Masse an HS1.",
"SafoutLsScg Short circuit to ground at LS.": "SafoutLsScg Kurzschluss nach Masse an der Low-Side.",
"SafoutHsScb Short circuit to higher potential (e.g. battery) at a HS.":
 "SafoutHsScb Kurzschluss nach Plus (z. B. Batterie) an einer High-Side.",
"SafoutLsScb Short circuit to higher potential (e.g. battery) at the LS.":
 "SafoutLsScb Kurzschluss nach Plus (z. B. Batterie) an der Low-Side.",
"SafoutOl Open load at LS or HS.": "SafoutOl Leitungsunterbrechung an der Low-Side oder High-Side.",
"SafoutLsDeactvd Low side is deactivated by API, no safout actuation possible Possible cause: Short circuit to GND at the LS.":
 "SafoutLsDeactvd Low-Side wurde über die API deaktiviert, keine Safout-Ansteuerung möglich. Mögliche Ursache: Kurzschluss nach Masse an der Low-Side.",
"Short circuit of sensor to external source or defective sensor":
 "Kurzschluss des Sensors nach Fremdspannung oder Sensor defekt",
"Short circuit of sensor to ground or defective sensor":
 "Kurzschluss des Sensors nach Masse oder Sensor defekt",
"Short circuit of wiring to external source": "Kurzschluss der Verkabelung nach Fremdspannung",
"Short circuit of wiring to ground": "Kurzschluss der Verkabelung nach Masse",
"Short circuit in wiring or injector": "Kurzschluss in der Verkabelung oder im Injektor",
"Sensor defective or short circuit to external source": "Sensor defekt oder Kurzschluss nach Fremdspannung",
"Sensor defective or short circuit to ground": "Sensor defekt oder Kurzschluss nach Masse",
"Too low pressure at High pressure pump inlet due clogged filter, leaking low pressure tubes, electric pre supply pump defective or gear pump defective":
 "Zu niedriger Druck am Eingang der Hochdruckpumpe durch verstopften Filter, undichte Niederdruckleitungen, defekte elektrische Vorförderpumpe oder defekte Zahnradpumpe",
"Check low pressure system for clogging (specially fuel filter)":
 "Niederdrucksystem auf Verstopfung prüfen (besonders den Kraftstofffilter)",
"Check high pressure part for leakages (internal / external)":
 "Hochdruckteil auf Undichtigkeiten prüfen (innen und außen)",
"Check High pressure pump for efficiency": "Hochdruckpumpe auf Förderleistung prüfen",
"Check injectors for tightness": "Injektoren auf Dichtheit prüfen",
"Leakage in the high pressure system:": "Undichtigkeit im Hochdrucksystem:",
"injection nozzle stuck in open position, low efficiency of high pressure pump, internal leakage of injector, leaking pressure control valve":
 "Einspritzdüse in geöffneter Stellung festsitzend, geringe Förderleistung der Hochdruckpumpe, innere Undichtigkeit des Injektors, undichtes Druckregelventil",
"Check tubing between pre supply and gear pump": "Leitung zwischen Vorförderpumpe und Zahnradpumpe prüfen",
"Check PCV for tightness in closed position  (100% PWM)":
 "Druckregelventil (PCV) in geschlossener Stellung auf Dichtheit prüfen (100 % PWM)",
"Check feeding of pre supply pump (possibly low due to clogged tubes at tank outlet)":
 "Zulauf der Vorförderpumpe prüfen (möglicherweise zu gering durch verstopfte Leitungen am Tankauslass)",
"Check presence and correct connection of the PM Sensor to the network, Check correct functioning of the CAN controller. Check wiring.":
 "Prüfen, ob der Partikelsensor am Netz ist und korrekt verbunden. Funktion des CAN-Controllers prüfen. Verkabelung prüfen.",
"Defective CAN controller of PM Sensor, CAN cable disconnected or broken. Short circuit in wiring.":
 "Defekter CAN-Controller des Partikelsensors, CAN-Leitung getrennt oder gebrochen. Kurzschluss in der Verkabelung.",
"Check presence and correct connection of the ABS / ASR / ESP to the network, Check correct functioning of the CAN controller. Check wiring.":
 "Prüfen, ob ABS/ASR/ESP am Netz sind und korrekt verbunden. Funktion des CAN-Controllers prüfen. Verkabelung prüfen.",
"Defective CAN controller of ABS / ASR / ESP, CAN cable disconnected or broken. Short circuit in wiring.":
 "Defekter CAN-Controller von ABS/ASR/ESP, CAN-Leitung getrennt oder gebrochen. Kurzschluss in der Verkabelung.",
"Check CAN communication with PM sensor": "CAN-Kommunikation mit dem Partikelsensor prüfen",
"CAN communication disturbance with PM Sensor or PM sensor CAN matrix wrongly configured":
 "Störung der CAN-Kommunikation mit dem Partikelsensor oder die CAN-Matrix des Partikelsensors ist falsch konfiguriert",
"SCR Reagent Heating": "SCR-Reagenzheizung",
"The two input signals that are relevant for the chosen angle sensor type are inconsistent":
 "Die beiden Eingangssignale, die für den gewählten Winkelsensortyp maßgeblich sind, sind zueinander nicht plausibel",
"U1 is lower than its specified minimal value": "U1 liegt unter dem vorgegebenen Minimalwert",
"U1 is higher than its specified maximal value": "U1 liegt über dem vorgegebenen Maximalwert",
"U2 is lower than its specified minimal value": "U2 liegt unter dem vorgegebenen Minimalwert",
"U2 is higher than its specified maximal value": "U2 liegt über dem vorgegebenen Maximalwert",
"Check NOx Sensor": "NOx-Sensor prüfen",
"Check NOx Upstream Sensor": "NOx-Sensor vor dem Katalysator prüfen",
"NOx Sensor (CAN)": "NOx-Sensor (CAN)",
"NH3 Sensor": "NH3-Sensor",
"Replace NH3 Sensor": "NH3-Sensor ersetzen",
"Defective NH3 Sensor": "NH3-Sensor defekt",
"EGR Valve": "AGR-Ventil",
"CAN Bus": "CAN-Bus",
"Air flow meter": "Luftmassenmesser",
"Exhaust Flap actuator": "Abgasklappen-Stellantrieb",
"No intervention necessary on this fault.": "Bei diesem Fehler ist kein Eingriff erforderlich.",
"No action needed, as long as failure \"jammed valve is not detected\"":
 "Keine Maßnahme erforderlich, solange der Fehler „klemmendes Ventil\" nicht ansteht",
"Reinitialize drift compensation values using UDS service Routine Control (Id $0242)":
 "Driftkompensationswerte über den UDS-Dienst Routine Control (Id $0242) neu initialisieren",
"Check timing configuration with hardware compatibility, check termination resistors and network connection and contacts. Short circuits to external source, ground or CAN High to Low.Monitor CAN communication for erroneous behaviour of a participant.":
 "Timing-Konfiguration auf Hardwareverträglichkeit prüfen, Abschlusswiderstände sowie Netzanbindung und Kontakte prüfen. Auf Kurzschlüsse nach Fremdspannung, nach Masse oder zwischen CAN High und Low prüfen. CAN-Kommunikation auf fehlerhaftes Verhalten eines Teilnehmers überwachen.",
"Wrong configuration of CAN timing (Prescaler, synchronization jump width, sampling, propagation and phase segments), bad termination resistors, defective network connection and contacts or defective CAN controller with erroneous messages.":
 "Falsche Konfiguration des CAN-Timings (Prescaler, Synchronisations-Sprungweite, Abtastung, Propagation- und Phasensegmente), schlechte Abschlusswiderstände, defekte Netzanbindung und Kontakte oder defekter CAN-Controller mit fehlerhaften Botschaften.",
"The default values are used:": "Es werden die Ersatzwerte verwendet:",
"High battery voltage, high temperature inside ECU, high load or wiring problem":
 "Hohe Batteriespannung, hohe Temperatur im Steuergerät, hohe Last oder Problem in der Verkabelung",
"Ambient pressure sensor inside ECU is defect": "Der Umgebungsdrucksensor im Steuergerät ist defekt",
"Note: failure can also be caused, if the real exhaust temperature differes from the calculated one due to a failure in the engine like:":
 "Hinweis: Der Fehler kann auch entstehen, wenn die tatsächliche Abgastemperatur durch einen Motorfehler von der berechneten abweicht, etwa durch:",
"wrong injection pressure,": "falschen Einspritzdruck,",
"wrong injection begin": "falschen Einspritzbeginn",
"wrong EGR rate": "falsche AGR-Rate",
"Therefore check also the engine system, if the failure can not be repaired easily.":
 "Prüfen Sie deshalb auch das Motorsystem, wenn sich der Fehler nicht ohne Weiteres beheben lässt.",
"Power stage shut off.": "Endstufe abgeschaltet.",
"Power stage is switched off by disabling the TLE7209/CJ230 chip and the PWM output set to -10.00%.":
 "Die Endstufe wird durch Abschalten des Chips TLE7209/CJ230 deaktiviert und der PWM-Ausgang auf -10,00 % gesetzt.",
"Reprogram IMA code": "IMA-Code neu programmieren",
"if defect persists: replace EDC": "Wenn der Defekt bestehen bleibt: EDC ersetzen",
"Invalid IMA code has been programmed": "Es wurde ein ungültiger IMA-Code programmiert",
"wrong programming/flashing of the EDC (initialization of EEPROM)":
 "Falsche Programmierung bzw. Flashen des EDC (Initialisierung des EEPROM)",
"internal defect of the ECU": "Interner Defekt des Steuergeräts",
"Wrong programming/flashing of the ECM, internal defect of the ECM.":
 "Falsche Programmierung bzw. Flashen des Motorsteuergeräts, interner Defekt des Motorsteuergeräts.",
"Try to flash the ECM correctly with a proper dataset, if defect persists: replace ECM.":
 "Versuchen, das Motorsteuergerät mit einem korrekten Datensatz neu zu flashen. Wenn der Defekt bestehen bleibt: Motorsteuergerät ersetzen.",
"Check exhaust gas system, check wiring of lambda sensor, check accuracy of lambda and air flow sensor, reset all learning factors of LSU in EEPROM and recheck the accuracy of LSU, check injection system, if necessary replace lambda sensor (and reset all learning values in EEPROM with tester)":
 "Abgasanlage prüfen, Verkabelung der Lambdasonde prüfen, Genauigkeit von Lambdasonde und Luftmassenmesser prüfen, alle Lernwerte der LSU im EEPROM zurücksetzen und die Genauigkeit der LSU erneut prüfen, Einspritzsystem prüfen, bei Bedarf Lambdasonde ersetzen (und alle Lernwerte im EEPROM mit dem Tester zurücksetzen)",
"Check entire wiring of lambda sensor, check lambda sensor itself, if necessary replace lambda sensor (and reset all learning values in EEPROM with tester)":
 "Gesamte Verkabelung der Lambdasonde prüfen, Lambdasonde selbst prüfen, bei Bedarf Lambdasonde ersetzen (und alle Lernwerte im EEPROM mit dem Tester zurücksetzen)",
"UREA level too low (suction of air)": "Harnstofffüllstand (AdBlue) zu niedrig, es wird Luft angesaugt",
"Fouling or blockage of the air mass sensor, inaccurate sensor due to ageing, leakage or obstruction in the intake duct, jammed EGR actuator, defective VTG/WG":
 "Verschmutzung oder Verstopfung des Luftmassenmessers, ungenauer Sensor durch Alterung, Undichtigkeit oder Verstopfung im Ansaugtrakt, klemmender AGR-Steller, defekte VTG bzw. defektes Wastegate",
"Check of wiring, replace Fan PWM Actuator": "Verkabelung prüfen, PWM-Steller des Lüfters ersetzen",
"Check connectors to SCU": "Steckverbinder zur SCU prüfen",
"Check harness to SCU": "Kabelbaum zur SCU prüfen",
"Check generator": "Generator prüfen",
"Check battery": "Batterie prüfen",
"Check vehicle harness": "Fahrzeugkabelbaum prüfen",
"Fault of the vehicle voltage supply system.": "Fehler im Spannungsversorgungssystem des Fahrzeugs.",
"1) Defect of generator": "1) Defekt des Generators",
"Transient Optimized for driveline disengaged": "Transientenoptimierung bei ausgekuppeltem Antriebsstrang",
"If engine speed exceeds 1720.00rpm  more than 4.00- times (i.e. the previous reactions did not limit the engine speed) the engine is stopped by the irreversible power stage switch off.":
 "Überschreitet die Motordrehzahl mehr als 4-mal 1720,00/min (die vorherigen Reaktionen haben die Drehzahl also nicht begrenzt), wird der Motor durch die irreversible Abschaltung der Endstufe gestoppt.",
"The two input signals (flgPin1_u8, flgPin2_u8) are inconsistent. This error is only reported if one of the following module functions is selected: SwtBtn_Fct2Sig_E, SwtBtn_Fct2SigInvSig1_E, SwtBtn_Fct2SigInvSig2_E, SwtBtn_Fct2SigInvBoth_E.":
 "Die beiden Eingangssignale (flgPin1_u8, flgPin2_u8) sind zueinander nicht plausibel. Dieser Fehler wird nur gemeldet, wenn eine der folgenden Modulfunktionen gewählt ist: SwtBtn_Fct2Sig_E, SwtBtn_Fct2SigInvSig1_E, SwtBtn_Fct2SigInvSig2_E, SwtBtn_Fct2SigInvBoth_E.",
}
