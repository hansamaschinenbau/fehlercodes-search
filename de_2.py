# -*- coding: utf-8 -*-
# Batch 2
T = {
"2) Defect of Battery": "2) Defekt der Batterie",
"3) Defect of vehicle harness": "3) Defekt des Fahrzeugkabelbaums",
"4) Defect of harness between vehicle and SCU": "4) Defekt des Kabelbaums zwischen Fahrzeug und SCU",
"5) Connectors oxidized": "5) Steckverbinder oxidiert",
"Check of wiring or replace pre supply pump.": "Verkabelung prüfen oder Vorförderpumpe ersetzen.",
"Check low pressure system for clogging (e.g. fuel filter).":
 "Niederdrucksystem auf Verstopfung prüfen (z. B. Kraftstofffilter).",
"Check fuel feeding on pre filter (possibly low due to clogged tubes at tank outlet).":
 "Kraftstoffzulauf am Vorfilter prüfen (möglicherweise zu gering durch verstopfte Leitungen am Tankauslass).",
"Check high pressure part for leakages (internal / external).":
 "Hochdruckteil auf Undichtigkeiten prüfen (innen und außen).",
"Replace fuel filter.": "Kraftstofffilter ersetzen.",
"Replace High pressure pump.": "Hochdruckpumpe ersetzen.",
"Replace injectors.": "Injektoren ersetzen.",
"Check wiring and sensor": "Verkabelung und Sensor prüfen",
"Check battery voltage, check wiring for correct voltage supply of the connected sensor and the ECM.":
 "Batteriespannung prüfen, Verkabelung auf korrekte Spannungsversorgung des angeschlossenen Sensors und des Motorsteuergeräts prüfen.",
"Excessive battery voltage, defect in wiring harness, electrical failure in connected sensors or in the ECM":
 "Überhöhte Batteriespannung, Defekt im Kabelbaum, elektrischer Fehler in angeschlossenen Sensoren oder im Motorsteuergerät",
"PWM actuator doesn’t work properly (only for WG and pnumatic VGT Turbo)":
 "Der PWM-Steller arbeitet nicht einwandfrei (nur bei Wastegate- und pneumatischem VGT-Turbolader)",
"PWM actuator doesn’t work properly (only for WG and pnumatic VGT Turbo).":
 "Der PWM-Steller arbeitet nicht einwandfrei (nur bei Wastegate- und pneumatischem VGT-Turbolader).",
"Check Relay": "Relais prüfen",
"Relay defect.": "Relais defekt.",
"Check of wiring, replace Urea Tank Heater": "Verkabelung prüfen, Harnstofftank-Heizung ersetzen",
"Check of wiring, replace Urea pump motor": "Verkabelung prüfen, Motor der Harnstoffpumpe ersetzen",
"Check of wiring, replace Urea Reverting Valve Actuator":
 "Verkabelung prüfen, Stellantrieb des Harnstoff-Umschaltventils ersetzen",
"Check and replace sensor.": "Sensor prüfen und ersetzen.",
"CAN Bus BCM": "CAN-Bus BCM",
"ECU internal Check": "Interne Prüfung des Steuergeräts",
"Engine speed sensing": "Drehzahlerfassung",
"Injector PCL": "Injektor PCL",
"Cooling fan control": "Lüftersteuerung",
"Injector Adjustment programming: check of missing injector adjustment value programming (IMA codes): injector %":
 "Injektorabgleich-Programmierung: Prüfung auf fehlende Programmierung der Abgleichwerte (IMA-Codes): Injektor %",
"Lambda Sensing": "Lambda-Erfassung",
"SCR Dosing valve": "SCR-Dosierventil",
"Turbocharger control": "Turbolader-Steuerung",
"SCR Reagent Qualtity": "SCR-Reagenzqualität",
"SCR Reagent Feeding": "SCR-Reagenzförderung",
"SCR Reagent Pump": "SCR-Reagenzpumpe",
"SCR Inducement": "SCR-Inducement",
"Clean sensor and check intake system, replace air mass sensor if necessary, check EGR actuators and boost pressure actuator.":
 "Sensor reinigen und Ansaugsystem prüfen, Luftmassenmesser bei Bedarf ersetzen, AGR-Steller und Ladedrucksteller prüfen.",
"Check wiring and the accuracy of the air mass sensor and replace it if necessary":
 "Verkabelung und Genauigkeit des Luftmassenmessers prüfen und diesen bei Bedarf ersetzen",
"Inaccurate or defective air mass sensor, or defect in the wiring of the HFM sensor.":
 "Ungenauer oder defekter Luftmassenmesser oder Defekt in der Verkabelung des HFM-Sensors.",
"Reset HFM learning drift correction factors using UDS service Routine Control (Id $0242)":
 "Lern- und Driftkorrekturfaktoren des HFM über den UDS-Dienst Routine Control (Id $0242) zurücksetzen",
"Check wiring of the air mass sensor, replace air mass sensor":
 "Verkabelung des Luftmassenmessers prüfen, Luftmassenmesser ersetzen",
"Defect in wiring, defective air mass sensor": "Defekt in der Verkabelung, Luftmassenmesser defekt",
"Check air mass flow sensor, air duct, EGR actuators and their wiring":
 "Luftmassenmesser, Luftkanal, AGR-Steller und deren Verkabelung prüfen",
"EGR valve sticks (only if present)": "AGR-Ventil klemmt (nur falls vorhanden)",
"Reprogram ECM, replace ECM": "Motorsteuergerät neu programmieren, Motorsteuergerät ersetzen",
"Check the wiring.": "Verkabelung prüfen.",
"Check Thermostat functionality": "Funktion des Thermostats prüfen",
"According to FIDs.": "Gemäß FIDs.",
"Check failure source for engine shut off (Fid_EngShOff)":
 "Fehlerquelle für die Motorabschaltung prüfen (Fid_EngShOff)",
"Replace NH3 sensor": "NH3-Sensor ersetzen",
"Wiring defect": "Verkabelungsfehler",
"NOx Sensor defect": "NOx-Sensor defekt",
"NOx Sensor defect.": "NOx-Sensor defekt.",
"CAN NOx Sensor": "CAN NOx-Sensor",
"Check NOx Sensor.": "NOx-Sensor prüfen.",
"Check wiring (specially heating wires).": "Verkabelung prüfen, besonders die Heizungsleitungen.",
"Check NOx Sensor Upstream.": "NOx-Sensor vor dem Katalysator prüfen.",
"NOx Sensor upstream defect.": "NOx-Sensor vor dem Katalysator defekt.",
"Check presence and correct connection of the Tachograph or of the Instrument Cluster to the network, Check correct functioning of the CAN controller. Check wiring.":
 "Prüfen, ob Tachograph bzw. Kombiinstrument am Netz sind und korrekt verbunden. Funktion des CAN-Controllers prüfen. Verkabelung prüfen.",
"Defective CAN controller of Tachograph or Instrument Cluster, CAN cable disconnected or broken. Short circuit in wiring.":
 "Defekter CAN-Controller des Tachographen oder des Kombiinstruments, CAN-Leitung getrennt oder gebrochen. Kurzschluss in der Verkabelung.",
"Check presence and correct connection of the BC to the network, Check correct functioning of the BC CAN controller and its voltage supply. Check wiring.":
 "Prüfen, ob der Body Computer am Netz ist und korrekt verbunden. Funktion seines CAN-Controllers und dessen Spannungsversorgung prüfen. Verkabelung prüfen.",
"Defective CAN controller of Body Computer , undervoltage of BC, missing BC, CAN cable connecting the BC is disconnected or broken. Short circuit in wiring.":
 "Defekter CAN-Controller des Body Computer, Unterspannung am Body Computer, fehlender Body Computer, dessen CAN-Leitung getrennt oder gebrochen. Kurzschluss in der Verkabelung.",
"Check presence and correct connection of the Transmission Controller to the network, Check correct functioning of the CAN controller. Check wiring.":
 "Prüfen, ob das Getriebesteuergerät am Netz ist und korrekt verbunden. Funktion des CAN-Controllers prüfen. Verkabelung prüfen.",
"Defective CAN controller of Transmission Controller, CAN cable disconnected or broken. Short circuit in wiring.":
 "Defekter CAN-Controller des Getriebesteuergeräts, CAN-Leitung getrennt oder gebrochen. Kurzschluss in der Verkabelung.",
"Defective CAN controller of Vehicle Controller, CAN cable disconnected or broken. Short circuit in wiring.":
 "Defekter CAN-Controller des Fahrzeugsteuergeräts, CAN-Leitung getrennt oder gebrochen. Kurzschluss in der Verkabelung.",
"Low priority for override control is activated": "Niedrige Priorität für die Override-Steuerung ist aktiv",
"Check Reagent, if correct concentration": "Reagenz auf korrekte Konzentration prüfen",
"Check Dosing quantity of SCR system": "Dosiermenge des SCR-Systems prüfen",
"Check if engine raw emissions are OK (e.g. drive vehicle at constant speed without Reagent injection and compare measured with estimated NOx with tester), if not check:":
 "Prüfen, ob die Rohemissionen des Motors in Ordnung sind (z. B. Fahrzeug mit konstanter Geschwindigkeit ohne Reagenzeinspritzung fahren und den gemessenen mit dem geschätzten NOx-Wert am Tester vergleichen). Falls nicht, prüfen:",
"Humidity Sensor": "Feuchtesensor",
"Fuel pressure sensor": "Kraftstoffdrucksensor",
"Injection timing": "Einspritzzeitpunkt",
"Remove obstruction or replace oil drain line": "Verstopfung beseitigen oder Ölrücklaufleitung ersetzen",
"Check Pressure crackcase valve (PCV) valve and clear obstruction":
 "Kurbelgehäusedruckventil prüfen und Verstopfung beseitigen",
"Replace blow-by  filter if necessary.": "Blow-by-Filter bei Bedarf ersetzen.",
"Check obstructions:": "Auf Verstopfungen prüfen:",
"- Obstructed turbo oil drain": "- Verstopfter Ölrücklauf des Turboladers",
"- Obstructed engine crankcase vent": "- Verstopfte Kurbelgehäuseentlüftung",
"- Clogged engine blow-by filter": "- Zugesetzter Blow-by-Filter des Motors",
"Check NOx sensor, check system for presence other faults involving fuelling or air quantity determination.":
 "NOx-Sensor prüfen, System auf weitere Fehler prüfen, die die Kraftstoffzumessung oder die Luftmassenbestimmung betreffen.",
"Check wiring harness on open circuit": "Kabelbaum auf Unterbrechung prüfen",
"No reaction needed if failure isn't present again after short time, check load and output, check wiring, replace ECU":
 "Keine Maßnahme nötig, wenn der Fehler nach kurzer Zeit nicht erneut auftritt. Sonst Last und Ausgang prüfen, Verkabelung prüfen, Steuergerät ersetzen",
"No reaction needed if failure isn't present after short time, check load and output, check wiring, replace ECU.":
 "Keine Maßnahme nötig, wenn der Fehler nach kurzer Zeit nicht mehr ansteht. Sonst Last und Ausgang prüfen, Verkabelung prüfen, Steuergerät ersetzen.",
"No reaction needed if failure isn't present after short time, check load and output, check wiring, replace ECU":
 "Keine Maßnahme nötig, wenn der Fehler nach kurzer Zeit nicht mehr ansteht. Sonst Last und Ausgang prüfen, Verkabelung prüfen, Steuergerät ersetzen",
"Short circuit of wiring": "Kurzschluss in der Verkabelung",
"Check electrical system of vehicle": "Elektrische Anlage des Fahrzeugs prüfen",
"Too high Voltage fluctuations in system": "Zu starke Spannungsschwankungen im System",
"internal failure of ECU": "Interner Fehler des Steuergeräts",
"Check of wiring or replace EGR valve position sensor":
 "Verkabelung prüfen oder Positionssensor des AGR-Ventils ersetzen",
"Check of wiring or replace tachometer": "Verkabelung prüfen oder Drehzahlmesser ersetzen",
"Desired Exhaust Flap position can not be reached": "Die Sollposition der Abgasklappe wird nicht erreicht",
"Exhaust Flap sticks": "Abgasklappe klemmt",
"Exhaust Flap position sensor mismatched": "Lagesensor der Abgasklappe falsch zugeordnet",
"Check of wiring or replace Exhaust Flap valve position sensor.":
 "Verkabelung prüfen oder Lagesensor der Abgasklappe ersetzen.",
"High battery voltage, high temperature inside ECU, high load or wiring problem.":
 "Hohe Batteriespannung, hohe Temperatur im Steuergerät, hohe Last oder Problem in der Verkabelung.",
"Check of wiring, replace fuel filter heater": "Verkabelung prüfen, Kraftstofffilterheizung ersetzen",
"Sensor defective": "Sensor defekt",
"Check air mass meter, injectors and lambda sensor.": "Luftmassenmesser, Injektoren und Lambdasonde prüfen.",
"Calculated lambda may be wrong: air mass meter defect or injectors defect. Measured lambda-value wrong, check lambda sensor.":
 "Der berechnete Lambdawert kann falsch sein: Luftmassenmesser defekt oder Injektoren defekt. Ist der gemessene Lambdawert falsch, Lambdasonde prüfen.",
"Short Circuit or Open wire in wiring harness": "Kurzschluss oder Leitungsunterbrechung im Kabelbaum",
"Glow Plug": "Glühkerze",
"Check relay if available": "Relais prüfen, falls vorhanden",
"Check and replace glow plug": "Glühkerze prüfen und ersetzen",
"Check wiring, replace fuel injector of cylinder 1.": "Verkabelung prüfen, Injektor von Zylinder 1 ersetzen.",
"Check wiring, replace fuel injector of cylinder 2.": "Verkabelung prüfen, Injektor von Zylinder 2 ersetzen.",
"Check wiring, replace fuel injector of cylinder 3.": "Verkabelung prüfen, Injektor von Zylinder 3 ersetzen.",
"Check wiring, replace fuel injector of cylinder 4.": "Verkabelung prüfen, Injektor von Zylinder 4 ersetzen.",
"Lambda sensor Wiring": "Verkabelung der Lambdasonde",
"Check wiring and accuracy of lambda sensor, check functioning of injection system and EGR actuators, if necessary replace lambda sensor (and reset all learning values in EEPROM with tester)":
 "Verkabelung und Genauigkeit der Lambdasonde prüfen, Funktion von Einspritzsystem und AGR-Stellern prüfen, bei Bedarf Lambdasonde ersetzen (und alle Lernwerte im EEPROM mit dem Tester zurücksetzen)",
"Defect in wiring of lambda sensor, inaccurate or defective lambda sensor, problems with EGR actuators or injection system":
 "Defekt in der Verkabelung der Lambdasonde, ungenaue oder defekte Lambdasonde, Probleme mit den AGR-Stellern oder dem Einspritzsystem",
"Leakage or blockage in exhaust gas system, defect in wiring of lambda sensor, inaccurate lambda or air flow sensor, problems in injection system (e.g. blockage in injectors)":
 "Undichtigkeit oder Verstopfung in der Abgasanlage, Defekt in der Verkabelung der Lambdasonde, ungenaue Lambdasonde oder ungenauer Luftmassenmesser, Probleme im Einspritzsystem (z. B. verstopfte Injektoren)",
"Leakage or blockage in exhaust gas system, defect in wiring of lambda sensor, inaccurate lambda or air flow sensor, problems in injection system (e.g. leaky injectors)":
 "Undichtigkeit oder Verstopfung in der Abgasanlage, Defekt in der Verkabelung der Lambdasonde, ungenaue Lambdasonde oder ungenauer Luftmassenmesser, Probleme im Einspritzsystem (z. B. undichte Injektoren)",
"if necessary replace lambda sensor (and reset the learning factors in EEPROM with tester)":
 "Bei Bedarf Lambdasonde ersetzen (und die Lernfaktoren im EEPROM mit dem Tester zurücksetzen)",
"Disconnected lambda sensor.": "Lambdasonde nicht angeschlossen.",
"Check entire wiring of lambda sensor, check lambda sensor itself, if necessary replace lambda sensor (and reset the learning factors in EEPROM with tester)":
 "Gesamte Verkabelung der Lambdasonde prüfen, Lambdasonde selbst prüfen, bei Bedarf Lambdasonde ersetzen (und die Lernfaktoren im EEPROM mit dem Tester zurücksetzen)",
"Change lubrication oil and reset the fuel-in-oil calculation via tester, using UDS Routine Control Service (ID $0255)":
 "Motoröl wechseln und die Kraftstoffeintrags-Berechnung über den Tester zurücksetzen, mit dem UDS-Dienst Routine Control (ID $0255)",
"Check of wiring, replace Metering Unit": "Verkabelung prüfen, Zumesseinheit ersetzen",
"Contact Help desk": "Help Desk kontaktieren",
"The engine speed is limited to 1500.00rpm with a ramp 16384000.00rpm/s (to prevent jumps - comfort limitation) Additionally the injection is switched off at engine speed > 1600.00rpm, i.e. engine speed \"stalls with misfiring\" at 1600.00rpm, and the failure \"EngICO\" is set (see description of \"EngICO\") additionally.":
 "Die Motordrehzahl wird mit einer Rampe von 16384000,00/min pro Sekunde auf 1500,00/min begrenzt (um Sprünge zu vermeiden, Komfortbegrenzung). Zusätzlich wird die Einspritzung bei einer Drehzahl über 1600,00/min abgeschaltet, die Drehzahl „bricht bei 1600,00/min mit Aussetzern ein\", und der Fehler „EngICO\" wird zusätzlich gesetzt (siehe dessen Beschreibung).",
"ECU defective or wrong calibration.": "Steuergerät defekt oder falsche Kalibrierung.",
"Check wiring and pressure control valve.": "Verkabelung und Druckregelventil prüfen.",
"Replace pressure control valve and reset EEPROM learning datas resp. execute first learning with tester.":
 "Druckregelventil ersetzen und die Lerndaten im EEPROM zurücksetzen bzw. die Erstanlernung mit dem Tester durchführen.",
"Fuel pressure control valve not OK.": "Kraftstoffdruckregelventil nicht in Ordnung.",
"Pressure control valve": "Druckregelventil",
"Check of wiring, replace Pressure Control Valve": "Verkabelung prüfen, Druckregelventil ersetzen",
"Check wiring and the accuracy of the boost pressure sensor and replace it if necessary":
 "Verkabelung und Genauigkeit des Ladedrucksensors prüfen und diesen bei Bedarf ersetzen",
"Inaccurate or defective boost pressure sensor, defect in the wiring":
 "Ungenauer oder defekter Ladedrucksensor, Defekt in der Verkabelung",
"Fuel pressure control Metering unit": "Kraftstoffdruckregelung, Zumesseinheit",
"Metering unit stuck in open position, zero-delivery throttle clogged, metering unit without power due to electrical error.":
 "Zumesseinheit in geöffneter Stellung festsitzend, Nullförderdrossel verstopft, Zumesseinheit durch einen elektrischen Fehler ohne Spannung.",
"Check PCV for opening (PWM=0% --> no pressure)":
 "Druckregelventil auf Öffnen prüfen (PWM = 0 % → kein Druck)",
"Check wiring harness for \"external\" electric power (short circuit)":
 "Kabelbaum auf Fremdspannung prüfen (Kurzschluss)",
"Check return tube from PCV to tank for clogging":
 "Rücklaufleitung vom Druckregelventil zum Tank auf Verstopfung prüfen",
"Replace sensor if necessary and reset learning values in EEPROM / start New learning":
 "Sensor bei Bedarf ersetzen und die Lernwerte im EEPROM zurücksetzen bzw. eine Neuanlernung starten",
"Rail pressure sensor signal inaccurate": "Signal des Rail-Drucksensors ungenau",
"Check wiring/rail pressure sensor.": "Verkabelung bzw. Rail-Drucksensor prüfen.",
"Replace sensor if necessary and reset learning values in EEPROM":
 "Sensor bei Bedarf ersetzen und die Lernwerte im EEPROM zurücksetzen",
"Refill reducing agent tank": "Reduktionsmitteltank auffüllen",
"Check if UREA level was OK when failure occurred (see ambient conditions).":
 "Prüfen, ob der Harnstofffüllstand beim Auftreten des Fehlers in Ordnung war (siehe Umgebungsbedingungen).",
"Check if back flow line into tank is open (with test: adjust system to normal pressure (5bar) and check, if pressure is constant, if not, stop pump --> pressure must drop down (=system emptying through back flow line)).":
 "Prüfen, ob die Rücklaufleitung in den Tank frei ist. Test: System auf Normaldruck (5 bar) bringen und prüfen, ob der Druck konstant bleibt. Falls nicht, Pumpe stoppen – der Druck muss abfallen (das System entleert sich über die Rücklaufleitung).",
"Back flow into tank clogged": "Rücklauf in den Tank verstopft",
"Back flow tube into tank clogged.": "Rücklaufleitung in den Tank verstopft.",
"Check if Back flow tube free.": "Prüfen, ob die Rücklaufleitung frei ist.",
"Pump control not OK (e.g. pump is running on max due to electric failure).":
 "Pumpensteuerung nicht in Ordnung (z. B. läuft die Pumpe wegen eines elektrischen Fehlers auf Maximum).",
"UREA pressure sensor shows too high values.": "Der Harnstoff-Drucksensor zeigt zu hohe Werte an.",
"UREA pressure sensor shows too low values.": "Der Harnstoff-Drucksensor zeigt zu niedrige Werte an.",
"UREA pressure sensor stuck.": "Der Harnstoff-Drucksensor hängt fest.",
"Check, if enough UREA was in tank when failure occurred (ambient conditions)":
 "Prüfen, ob beim Auftreten des Fehlers genug Harnstoff im Tank war (Umgebungsbedingungen)",
"Check if pump can reach enough pressure with tester: set system under normal pressure (5 bar) :":
 "Mit dem Tester prüfen, ob die Pumpe genug Druck aufbaut: System auf Normaldruck (5 bar) bringen:",
"- check if there is an external leakage (visible check)":
 "- Prüfen, ob eine äußere Undichtigkeit vorliegt (Sichtprüfung)",
"Leakage in the UREA system outside or internal (i.e. back flow into tank, leakage into pump housing, external leakage).":
 "Undichtigkeit im Harnstoffsystem, außen oder innen (also Rücklauf in den Tank, Undichtigkeit ins Pumpengehäuse, äußere Undichtigkeit).",
"Pump not delivering enough.": "Die Pumpe fördert nicht genug.",
"Check if Reverse valve works with tester: set UREA pressure to 5 bar (dosing valve closed) - wait until pressure stable - actuate reverse valve --> if pressure does not drop down --> reverse valve does not work.":
 "Mit dem Tester prüfen, ob das Umschaltventil arbeitet: Harnstoffdruck auf 5 bar bringen (Dosierventil geschlossen), warten bis der Druck stabil ist, Umschaltventil ansteuern. Fällt der Druck nicht ab, arbeitet das Umschaltventil nicht.",
"Reverse valve does not work (blocked closed).": "Das Umschaltventil arbeitet nicht (in geschlossener Stellung blockiert).",
"Check wiring or replace accelerator pedal": "Verkabelung prüfen oder Fahrpedal ersetzen",
"Electronic disturbances, various hardware defects (ECU internal) or configuration problems":
 "Elektronische Störungen, verschiedene Hardwaredefekte (steuergeräteintern) oder Konfigurationsprobleme",
"Check wiring and the accuracy of the temperature sensor and replace it if necessary":
 "Verkabelung und Genauigkeit des Temperatursensors prüfen und diesen bei Bedarf ersetzen",
"Inaccurate or defective temperature sensor, defect in the wiring":
 "Ungenauer oder defekter Temperatursensor, Defekt in der Verkabelung",
"If failure not sporadic , replace ECM": "Wenn der Fehler nicht sporadisch auftritt, Motorsteuergerät ersetzen",
"Excessive processor temperature reached, Internal ECM problem":
 "Zu hohe Prozessortemperatur erreicht, internes Problem des Motorsteuergeräts",
"Check Functionality of VGT actuator and the corresponding position.":
 "Funktion des VGT-Stellers und die zugehörige Position prüfen.",
"Replace/Re-tighten clips and /or rubber line.": "Schellen und Gummileitung ersetzen bzw. nachziehen.",
"Air leak between control valve and TC actuator (only for WG and pnemumatic VGT turbo)":
 "Luftleckage zwischen Steuerventil und Turbolader-Steller (nur bei Wastegate- und pneumatischem VGT-Turbolader)",
"Check of wiring, replace PWM actuator.": "Verkabelung prüfen, PWM-Steller ersetzen.",
"Check of wiring or replace turbocharger control": "Verkabelung prüfen oder Turboladersteuerung ersetzen",
"Sensor defective or short circuit in wiring to external source":
 "Sensor defekt oder Kurzschluss in der Verkabelung nach Fremdspannung",
"Sensor defective or short circuit in wiring to ground":
 "Sensor defekt oder Kurzschluss in der Verkabelung nach Masse",
"Check of wiring or replace Urea Dosing Valve Actuator":
 "Verkabelung prüfen oder Stellantrieb des Harnstoff-Dosierventils ersetzen",
"Check Dosing valve actuator": "Stellantrieb des Dosierventils prüfen",
"Short circuit inside dosing valve actuator.": "Kurzschluss im Stellantrieb des Dosierventils.",
"Check and replace tank heater.": "Tankheizung prüfen und ersetzen.",
"Broken or disconnected wiring or defective relay":
 "Gebrochene oder getrennte Verkabelung oder defektes Relais",
"Check battery voltage, wiring, power stage and actuator":
 "Batteriespannung, Verkabelung, Endstufe und Steller prüfen",
"High battery voltage, high temperature inside ECU, high load or wiring problem or actuator defective":
 "Hohe Batteriespannung, hohe Temperatur im Steuergerät, hohe Last, Problem in der Verkabelung oder defekter Steller",
"Check Wiring Harness": "Kabelbaum prüfen",
"Check Heating element in pressure line": "Heizelement in der Druckleitung prüfen",
}
