package com.healthcare.scheduler;

public class ScheduleController {
    
    private ScheduleService scheduleService;

    public Appointment book(Long doctorId) {
        return scheduleService.bookAppointment(doctorId);
    }
}
