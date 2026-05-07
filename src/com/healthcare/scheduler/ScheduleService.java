package com.healthcare.scheduler;

public class ScheduleService {
    
    private DoctorRepository doctorRepository;
    private AppointmentRepository appointmentRepository;

    public Appointment bookAppointment(Long doctorId) {

        Doctor doctor = doctorRepository.findDoctor(doctorId);

        if(doctor.getAvailability()) {
            return appointmentRepository.create(doctorId);
        }

        return null;
    }
}
