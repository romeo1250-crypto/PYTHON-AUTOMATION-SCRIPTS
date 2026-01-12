#include <windows.h>
#include <highlevelmonitorconfigurationapi.h>
#include <physicalmonitorenumerationapi.h>
#include <stdio.h>

int main() {
    DWORD numMonitors;
    HMONITOR hMonitor = MonitorFromWindow(GetDesktopWindow(), MONITOR_DEFAULTTOPRIMARY);
    GetNumberOfPhysicalMonitorsFromHMONITOR(hMonitor, &numMonitors);

    PHYSICAL_MONITOR* pMonitors = (PHYSICAL_MONITOR*)malloc(sizeof(PHYSICAL_MONITOR) * numMonitors);
    GetPhysicalMonitorsFromHMONITOR(hMonitor, numMonitors, pMonitors);

    DWORD min, current, max;
    if (GetMonitorContrast(pMonitors[0].hPhysicalMonitor, &min, &current, &max)) {
        printf("Current contrast: %lu\n", current);
        SetMonitorContrast(pMonitors[0].hPhysicalMonitor, 70); // Set to 70
        printf("Contrast set to 70\n");
} else {
        printf("Failed to get or set contrast.\n");
}

    DestroyPhysicalMonitors(numMonitors, pMonitors);
    free(pMonitors);
    return 0;
}
