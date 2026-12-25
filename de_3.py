# -*- coding: utf-8 -*-
# Batch 3
T = {
"NoSuprt Selected function parameter for input device is not supported. Possible cause: Selected parameter value is reserved for future applications and not supported yet.":
 "NoSuprt Der gewählte Funktionsparameter für das Eingabegerät wird nicht unterstützt. Mögliche Ursache: Der gewählte Parameterwert ist für künftige Anwendungen reserviert und noch nicht unterstützt.",
"Further reactions according FID (see FID)": "Weitere Reaktionen gemäß FID (siehe FID)",
"Only according FID (See FID)": "Nur gemäß FID (siehe FID)",
"None except Fids": "Keine außer FIDs",
"None (except Fids).": "Keine (außer FIDs).",
"Only according FIDs.": "Nur gemäß FIDs.",
"Heating element in pressure line defect": "Heizelement in der Druckleitung defekt",
"Sensor defect": "Sensor defekt",
"Check wiring or replace sensor.": "Verkabelung prüfen oder Sensor ersetzen.",
"Inaccurate or defective tank temperature sensor.": "Ungenauer oder defekter Tanktemperatursensor.",
"Power supply voltage too low. Threshold depends on selected power supply voltage.":
 "Versorgungsspannung zu niedrig. Der Schwellwert hängt von der gewählten Versorgungsspannung ab.",
"ScbOrOl Signal voltage above threshold and internal pull- up resistor at output pin. Possible cause: Short circuit to higher potential (e.g. battery) or open load with pull-up resistor.":
 "ScbOrOl Signalspannung über dem Schwellwert bei internem Pull-up-Widerstand am Ausgangspin. Mögliche Ursache: Kurzschluss nach Plus (z. B. Batterie) oder Leitungsunterbrechung mit Pull-up-Widerstand.",
"ScbOrOl Signal voltage above threshold and internal pull-up resistor at output pin. Possible cause: Short circuit to higher potential (e.g. battery) or open load with pull-up resistor.":
 "ScbOrOl Signalspannung über dem Schwellwert bei internem Pull-up-Widerstand am Ausgangspin. Mögliche Ursache: Kurzschluss nach Plus (z. B. Batterie) oder Leitungsunterbrechung mit Pull-up-Widerstand.",
"Scb Signal voltage above threshold.": "Scb Signalspannung über dem Schwellwert.",
"SafoutHs2Deactvd High side 2 is deactivated by API Possible cause: Short circuit to GND at HS2.":
 "SafoutHs2Deactvd High-Side 2 wurde über die API deaktiviert. Mögliche Ursache: Kurzschluss nach Masse an HS2.",
"SafoutHs2Scg Short circuit to ground at HS2.": "SafoutHs2Scg Kurzschluss nach Masse an HS2.",
"Consistency check error.": "Konsistenzprüfung fehlgeschlagen.",
"Speed signal fault suspicion": "Verdacht auf fehlerhaftes Drehzahlsignal",
"Overspeed condition at motor.": "Überdrehzahl am Motor.",
"U is smaller than the low limit specified in the parameters (U<ULoThd).":
 "U liegt unter dem in den Parametern festgelegten unteren Grenzwert (U < ULoThd).",
"U is higher than the high limit specified in the parameters (U>UHiThd).":
 "U liegt über dem in den Parametern festgelegten oberen Grenzwert (U > UHiThd).",
"U is smaller than the low limit (warning) specified in the parameters (U<ULoWarnThd).":
 "U liegt unter dem in den Parametern festgelegten unteren Warngrenzwert (U < ULoWarnThd).",
"PerdAbvMax for DSM only: Period length > 700ms. Standstill pulse is missing (always reported) Possible cause: Short circuits or open loads":
 "PerdAbvMax nur bei DSM: Periodendauer über 700 ms. Der Stillstandsimpuls fehlt (wird immer gemeldet). Mögliche Ursache: Kurzschlüsse oder Leitungsunterbrechungen",
"DsmAirGap for DSM only: Pulse length < 64us (reported for frequencies > 5Hz) Possible cause: Air gap between gear and sensor too big":
 "DsmAirGap nur bei DSM: Impulslänge unter 64 µs (wird ab Frequenzen über 5 Hz gemeldet). Mögliche Ursache: Luftspalt zwischen Geberrad und Sensor zu groß",
"Error during the Custom preparation for the calibration of the maximum motor current. No stationary state was reached within the maximum waiting time.":
 "Fehler bei der kundenspezifischen Vorbereitung zur Kalibrierung des maximalen Motorstroms. Innerhalb der maximalen Wartezeit wurde kein stationärer Zustand erreicht.",
"Sensor supply voltage VSS2 too low.": "Sensorversorgungsspannung VSS2 zu niedrig.",
"I: Input config not supported": "I: Eingangskonfiguration nicht unterstützt",
"CAN Bus BSM": "CAN-Bus BSM",
"Fuel pressure control Pressure control valve": "Kraftstoffdruckregelung, Druckregelventil",
"SCR Reverting Valve": "SCR-Umschaltventil",
"Power stage is shut off.": "Die Endstufe wird abgeschaltet.",
"Power stage shut-off, i.e. the engine probably stalls or witches off due to too low fuel pressure.":
 "Endstufe abgeschaltet, der Motor geht wegen zu niedrigem Kraftstoffdruck vermutlich aus.",
"Power stage shut off (VGT actuator in open position).":
 "Endstufe abgeschaltet (VGT-Steller in geöffneter Stellung).",
"Power stage is shut-off Urea dosing valve actuator in closed position).":
 "Endstufe abgeschaltet (Stellantrieb des Harnstoff-Dosierventils in geschlossener Stellung).",
"Power stage for Urea Pump Module Motor Actuator is shut-off.":
 "Die Endstufe für den Motor des Harnstoff-Pumpenmoduls wird abgeschaltet.",
"Power stage is shut-off Urea Reverting Valve Actuator in open position).":
 "Endstufe abgeschaltet (Stellantrieb des Harnstoff-Umschaltventils in geöffneter Stellung).",
"The exhaust-gas recirculation control is shut off and constant default values are output.":
 "Die Abgasrückführungsregelung wird abgeschaltet, es werden feste Ersatzwerte ausgegeben.",
"EGR Control": "AGR-Regelung",
"ECU EEPROM": "Steuergerät-EEPROM",
"Accelerator Pedal": "Fahrpedal",
"Battery voltage": "Batteriespannung",
"Coolant temp sensor": "Kühlmitteltemperatursensor",
"SCR Control": "SCR-Regelung",
"NOx Sensing": "NOx-Erfassung",
"Ambient pressure sensor": "Umgebungsdrucksensor",
"Fuel filter heater": "Kraftstofffilterheizung",
"DPF Lube Oil monitoring": "DPF-Schmierölüberwachung",
"Fuel metering unit": "Kraftstoff-Zumesseinheit",
"Boost pressure": "Ladedruck",
"Boost temperature": "Ladelufttemperatur",
"Presupply pump": "Vorförderpumpe",
"Fuel pressure (Rail) sensor": "Kraftstoffdrucksensor (Rail)",
"SCR Reagent Tank Level": "SCR-Reagenzfüllstand",
"SCR Reagent Tank Temperatrue sensing": "SCR-Reagenztanktemperatur-Erfassung",
"Vehicle speed sensor": "Fahrzeuggeschwindigkeitssensor",
"J1939 Network #1, Primary Vehicle Network  Abnormal Update Rate":
 "J1939 Netzwerk 1, primäres Fahrzeugnetz, ungewöhnliche Aktualisierungsrate",
"Additional Release function becomes active a fast opening actuator is performed to try to unblock the actuator.":
 "Eine zusätzliche Freigabefunktion wird aktiv: Der Steller wird schnell geöffnet, um ihn freizubekommen.",
"Env.pressure is frozen at last valid value on preliminary failure and jumps to fixed replacement value 950.00hPa if failure is validated.":
 "Der Umgebungsdruck wird bei einem vorläufigen Fehler auf dem letzten gültigen Wert eingefroren und springt auf den festen Ersatzwert 950,00 hPa, sobald der Fehler bestätigt ist.",
"Usually the NOx signal is set to FFFF by the Sensor itself which causes a fix NOx concentration of 1.20-.":
 "Üblicherweise setzt der Sensor das NOx-Signal selbst auf FFFF, was zu einer festen NOx-Konzentration von 1,20 führt.",
"The dedicated injector is not corrected, i.e. the fuel quantity of this injector could deviate more than usual. Possibly irregular engine idle":
 "Der betroffene Injektor wird nicht korrigiert, seine Einspritzmenge kann also stärker abweichen als üblich. Möglicherweise unruhiger Motorleerlauf",
"Particulate sensor: Fault check to detect battery error at particulate sensor control unit":
 "Partikelsensor: Prüfung auf einen Batteriefehler am Steuergerät des Partikelsensors",
"No substitute function is active during defect debouncing. After the defect debouncing time has elapsed, switchover to the modelled replace value ASMod_dmIndAirRef or, if the model cannot be used because of another failure (FId_AFSSysErr present) a replacement value from a map depending on engine speed and pressure in the induction volume is used.":
 "Während der Fehlerentprellung ist keine Ersatzfunktion aktiv. Nach Ablauf der Entprellzeit wird auf den modellierten Ersatzwert ASMod_dmIndAirRef umgeschaltet. Lässt sich das Modell wegen eines anderen Fehlers nicht nutzen (FId_AFSSysErr steht an), wird ein Ersatzwert aus einem Kennfeld abhängig von Drehzahl und Druck im Ansaugvolumen verwendet.",
"The engine speed is limited to 1500.00rpm with a ramp 16384000.00rpm/s (to prevent jumps - comfort limitation) If engine speed  > 1600.00rpm the injection is switched off , i.e. engine speed \"stalls with misfiring\" at 1600.00rpm, and the failure \"EngICO\" is set (see description of \"EngICO\") additionally.":
 "Die Motordrehzahl wird mit einer Rampe von 16384000,00/min pro Sekunde auf 1500,00/min begrenzt (um Sprünge zu vermeiden, Komfortbegrenzung). Liegt die Drehzahl über 1600,00/min, wird die Einspritzung abgeschaltet, die Drehzahl „bricht bei 1600,00/min mit Aussetzern ein\", und der Fehler „EngICO\" wird zusätzlich gesetzt (siehe dessen Beschreibung).",
"Clean sensor and check intake system, replace air mass sensor if necessary, check EGR actuators and boost pressure actuator":
 "Sensor reinigen und Ansaugsystem prüfen, Luftmassenmesser bei Bedarf ersetzen, AGR-Steller und Ladedrucksteller prüfen",
"Clean sensor and check intake system, replace seals or tighten fasteners, replace air mass sensor if necessary, check EGR actuators and boost pressure actuator.":
 "Sensor reinigen und Ansaugsystem prüfen, Dichtungen ersetzen oder Befestigungen nachziehen, Luftmassenmesser bei Bedarf ersetzen, AGR-Steller und Ladedrucksteller prüfen.",
"Fouling or blockage of the air mass sensor, inaccurate sensor due to ageing, leakage or obstruction in the intake duct from air filter to compressor, jammed EGR actuator , defective VTG/WG.":
 "Verschmutzung oder Verstopfung des Luftmassenmessers, ungenauer Sensor durch Alterung, Undichtigkeit oder Verstopfung im Ansaugkanal zwischen Luftfilter und Verdichter, klemmender AGR-Steller, defekte VTG bzw. defektes Wastegate.",
"Check wiring of the intake air mass sensor and its accuracy and replace it if necessary, check intake duct and boost pressure actuator.":
 "Verkabelung und Genauigkeit des Luftmassenmessers prüfen und diesen bei Bedarf ersetzen, Ansaugkanal und Ladedrucksteller prüfen.",
"Defect in wiring, inaccurate or defective air mass sensor, leakage or obstruction in the intake duct, defective VTG/WG":
 "Defekt in der Verkabelung, ungenauer oder defekter Luftmassenmesser, Undichtigkeit oder Verstopfung im Ansaugkanal, defekte VTG bzw. defektes Wastegate",
"Check wiring of the intake air mass sensor and its accuracy and replace it if necessary, check intake duct, EGR actuators and boost pressure actuator.":
 "Verkabelung und Genauigkeit des Luftmassenmessers prüfen und diesen bei Bedarf ersetzen, Ansaugkanal, AGR-Steller und Ladedrucksteller prüfen.",
"Defect in wiring, inaccurate or defective air mass sensor, leakage or obstruction in the intake duct, jammed EGR actuator, defective VTG/WG":
 "Defekt in der Verkabelung, ungenauer oder defekter Luftmassenmesser, Undichtigkeit oder Verstopfung im Ansaugkanal, klemmender AGR-Steller, defekte VTG bzw. defektes Wastegate",
"Check wiring of the intake air mass sensor, replace air mass sensor":
 "Verkabelung des Luftmassenmessers prüfen, Luftmassenmesser ersetzen",
"Defect in wiring or defective air mass sensor": "Defekt in der Verkabelung oder Luftmassenmesser defekt",
"Defective air mass flow sensor, leakage in the air duct, electrical or mechanical defect in EGR actuators or defect in wiring of EGR actuators":
 "Defekter Luftmassenmesser, Undichtigkeit im Luftkanal, elektrischer oder mechanischer Defekt der AGR-Steller oder Defekt in deren Verkabelung",
"Defective air mass flow sensor, obstruction or leakage in air duct, electrical or mechanical defect in EGR actuators or defect in wiring of EGR actuators":
 "Defekter Luftmassenmesser, Verstopfung oder Undichtigkeit im Luftkanal, elektrischer oder mechanischer Defekt der AGR-Steller oder Defekt in deren Verkabelung",
"Defective air mass flow sensor, obstruction or leackage in air duct, electrical or mechanical defect in EGR actuators or defect in wiring of EGR actuators.":
 "Defekter Luftmassenmesser, Verstopfung oder Undichtigkeit im Luftkanal, elektrischer oder mechanischer Defekt der AGR-Steller oder Defekt in deren Verkabelung.",
"Defective air mass flow sensor, electrical or mechanical defect in EGR actuators or defect in wiring of EGR actuators.":
 "Defekter Luftmassenmesser, elektrischer oder mechanischer Defekt der AGR-Steller oder Defekt in deren Verkabelung.",
"Check air mass flow sensor, EGR actuators and their wiring.Replace EGR valve, if present.":
 "Luftmassenmesser, AGR-Steller und deren Verkabelung prüfen. AGR-Ventil ersetzen, falls vorhanden.",
"Check air mass flow sensor, air duct, EGR actuators and their wiring.":
 "Luftmassenmesser, Luftkanal, AGR-Steller und deren Verkabelung prüfen.",
"Replace air filter, remove obstructions or replace seals or tighten fasteners.":
 "Luftfilter ersetzen, Verstopfungen beseitigen, Dichtungen ersetzen oder Befestigungen nachziehen.",
"Replace EGR valve, if present.": "AGR-Ventil ersetzen, falls vorhanden.",
"Remove obstructions.": "Verstopfungen beseitigen.",
"Check obstructions or leakages:": "Auf Verstopfungen oder Undichtigkeiten prüfen:",
"- Clogged air filter": "- Zugesetzter Luftfilter",
"- Obstructed air intake to turbo, or outlet duct from compressor intake manifold or intake air line":
 "- Verstopfter Luftansaug zum Turbolader oder verstopfter Austrittskanal vom Verdichter zum Ansaugkrümmer bzw. zur Ansaugleitung",
"- Obstruction in exhaust line between manifold and ATS system, in muffler or exhaust stack":
 "- Verstopfung in der Abgasleitung zwischen Krümmer und Abgasnachbehandlung, im Schalldämpfer oder im Auspuff",
"- Air leak in duct from compressor to intake manifold or at intake manifold to engine joint (e.g.: gasket, P/T sensor sealing)":
 "- Luftleckage im Kanal vom Verdichter zum Ansaugkrümmer oder an der Verbindung Ansaugkrümmer–Motor (z. B. Dichtung, Abdichtung des Druck-/Temperatursensors)",
"- Gas leak in exhaust manifold to engine joint (e.g. gasket) or between turbine inlet to exhaust manifold joint.":
 "- Gasleckage an der Verbindung Abgaskrümmer–Motor (z. B. Dichtung) oder zwischen Turbineneintritt und Abgaskrümmer.",
"Obstruction in exhaust line between manifold and ATS system, in muffler or exhaust stack.":
 "Verstopfung in der Abgasleitung zwischen Krümmer und Abgasnachbehandlung, im Schalldämpfer oder im Auspuff.",
"Wrong programming? EEPROM defective?": "Falsche Programmierung? EEPROM defekt?",
"Check brake pedal switch": "Bremspedalschalter prüfen",
"Pedal state recognition defective or driver is pressing brake and accelerator at the same time":
 "Erkennung der Pedalstellung defekt, oder der Fahrer betätigt Bremse und Fahrpedal gleichzeitig",
"Replace alternator governor device or alternator": "Laderegler oder Lichtmaschine ersetzen",
"Alternator voltage governor defect": "Spannungsregler der Lichtmaschine defekt",
"Replace battery or alternator. Check ECU and wiring.":
 "Batterie oder Lichtmaschine ersetzen. Steuergerät und Verkabelung prüfen.",
"Battery defect, alternator defect, wiring problems (too high resistance) or ECU defect. Occurrence possible during cold start.":
 "Batterie defekt, Lichtmaschine defekt, Probleme in der Verkabelung (zu hoher Widerstand) oder Steuergerät defekt. Kann beim Kaltstart auftreten.",
"Broken main switch wiring to EDC.": "Unterbrochene Verkabelung des Hauptschalters zum EDC.",
"SCB main switch wiring to EDC.": "Kurzschluss nach Plus in der Verkabelung des Hauptschalters zum EDC.",
"Check charge-air cooler.": "Ladeluftkühler prüfen.",
"Charge air-cooler defective.": "Ladeluftkühler defekt.",
"Ensure that engine was not running in extreme ambient conditions.":
 "Sicherstellen, dass der Motor nicht unter extremen Umgebungsbedingungen betrieben wurde.",
"Check wiring and connectors (corrosion)": "Verkabelung und Steckverbinder prüfen (Korrosion)",
"Check accuracy of sensor, replacement of sensor": "Genauigkeit des Sensors prüfen, Sensor ersetzen",
"Very cold ambient conditions and cabin heater(s) on full power (specially if additional heaters using coolant temperature installed in the vehicle)":
 "Sehr kalte Umgebungsbedingungen und Kabinenheizung auf voller Leistung (besonders wenn zusätzliche Heizungen mit Kühlmittelanschluss verbaut sind)",
"Additional electrical resistance in the wiring (corroded connector)":
 "Zusätzlicher elektrischer Widerstand in der Verkabelung (korrodierter Steckverbinder)",
"Inaccurate sensor (although sensor does not exceed its signal range)":
 "Ungenauer Sensor (obwohl der Sensor seinen Signalbereich nicht verlässt)",
"Engine thermostat blogged in open position": "Motorthermostat in geöffneter Stellung blockiert",
"Engine thermostat blocked in open position": "Motorthermostat in geöffneter Stellung blockiert",
"If blocked, try to unlock.": "Falls blockiert, versuchen gangbar zu machen.",
"If not possible, replace thermostat.": "Falls das nicht möglich ist, Thermostat ersetzen.",
"Check sensor and mounting": "Sensor und Befestigung prüfen",
"Sensor defective or wrongly connected": "Sensor defekt oder falsch angeschlossen",
"Failure detected at start: The Engine Coolant Temperature value jumps to the fixed replacement value 9.96°C. As son as engine is in running condition, the temperature ramps to 79.96°C with the slope 0.07K/s , i.e. 79.96°C is reached 936.2285714285714 sec after engine start.":
 "Fehler beim Start erkannt: Die Kühlmitteltemperatur springt auf den festen Ersatzwert 9,96 °C. Sobald der Motor läuft, steigt die Temperatur mit 0,07 K/s auf 79,96 °C, dieser Wert wird also rund 936 Sekunden nach dem Motorstart erreicht.",
"Failure detected during engine running:": "Fehler bei laufendem Motor erkannt:",
"The Engine Coolant Temperature ramps to the fixed replacement value 79.96°C (engine in running condition) with 1.00K/s (rising up) or 1.00K/s (rising down)":
 "Die Kühlmitteltemperatur läuft bei laufendem Motor mit 1,00 K/s auf den festen Ersatzwert 79,96 °C zu, steigend wie fallend",
"Check thermostat check cooling system.": "Thermostat prüfen, Kühlsystem prüfen.",
"Check coolant temperature sensor plausibility by comparing to known temperature at 20°C and 80°C.":
 "Plausibilität des Kühlmitteltemperatursensors prüfen, durch Vergleich mit einer bekannten Temperatur bei 20 °C und 80 °C.",
"Thermostat is blocked open or closed or coolant flow restricted or coolant temperature sensor negative offset":
 "Thermostat in geöffneter oder geschlossener Stellung blockiert, Kühlmitteldurchfluss eingeschränkt oder negativer Offset des Kühlmitteltemperatursensors",
"Check presence and correct connection of the Reagent Tank level/temperature sensor to the network, Check correct functioning of the CAN controller. Check wiring.":
 "Prüfen, ob der Füllstands- und Temperatursensor des Reagenztanks am Netz ist und korrekt verbunden. Funktion des CAN-Controllers prüfen. Verkabelung prüfen.",
"Defective CAN controller of Reagent Tank level/temperature sensor, CAN cable disconnected or broken. Short circuit in wiring.":
 "Defekter CAN-Controller des Füllstands- und Temperatursensors im Reagenztank, CAN-Leitung getrennt oder gebrochen. Kurzschluss in der Verkabelung.",
"Check presence and correct connection of the  Body Computer to the network, Check correct functioning of the  CAN controller and its voltage supply. Check wiring.":
 "Prüfen, ob der Body Computer am Netz ist und korrekt verbunden. Funktion des CAN-Controllers und dessen Spannungsversorgung prüfen. Verkabelung prüfen.",
"Defective MIL/Body Controller or disturbed CAN communication":
 "Defekte MIL- bzw. Body-Steuerung oder gestörte CAN-Kommunikation",
"Check CAN configuration of message in BC.": "CAN-Konfiguration der Botschaft im Body Computer prüfen.",
"Wrong CAN configuration of message in BC.": "Falsche CAN-Konfiguration der Botschaft im Body Computer.",
"Check presence and correct connection of the BC to the network. Check correct functioning of the BC CAN controller and its voltage supply. Check wiring.":
 "Prüfen, ob der Body Computer am Netz ist und korrekt verbunden. Funktion seines CAN-Controllers und dessen Spannungsversorgung prüfen. Verkabelung prüfen.",
"Defective CAN controller of BC, under voltage of BC,  missing BC, CAN cable connecting the BC is disconnected or broken. Short circuit in wiring.":
 "Defekter CAN-Controller des Body Computer, Unterspannung am Body Computer, fehlender Body Computer, dessen CAN-Leitung getrennt oder gebrochen. Kurzschluss in der Verkabelung.",
"Check CAN bus wiring. A defect could cause error frames which lead to high bus load or send the CAN controller to \"bus off\" state.":
 "Verkabelung des CAN-Busses prüfen. Ein Defekt kann Error Frames erzeugen, die zu hoher Buslast führen oder den CAN-Controller in den Zustand „Bus Off\" versetzen.",
"CAN bus overload or disturbed, frame could not be received.":
 "CAN-Bus überlastet oder gestört, der Frame konnte nicht empfangen werden.",
"Check presence and correct connection of the Dash Display to the network, Check correct functioning of the CAN controller. Check wiring.":
 "Prüfen, ob das Display am Netz ist und korrekt verbunden. Funktion des CAN-Controllers prüfen. Verkabelung prüfen.",
"Defective CAN controller of Dash DIsplay, CAN cable disconnected or broken. Short circuit in wiring.":
 "Defekter CAN-Controller des Displays, CAN-Leitung getrennt oder gebrochen. Kurzschluss in der Verkabelung.",
"Check the presence and correct connection of the EDC to the network, Check correct functioning of the CAN controller. Check wiring.":
 "Prüfen, ob das EDC am Netz ist und korrekt verbunden. Funktion des CAN-Controllers prüfen. Verkabelung prüfen.",
}
