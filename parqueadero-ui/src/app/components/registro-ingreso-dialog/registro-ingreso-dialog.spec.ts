import { ComponentFixture, TestBed } from '@angular/core/testing';

import { RegistroIngresoDialog } from './registro-ingreso-dialog';

describe('RegistroIngresoDialog', () => {
  let component: RegistroIngresoDialog;
  let fixture: ComponentFixture<RegistroIngresoDialog>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [RegistroIngresoDialog]
    })
    .compileComponents();

    fixture = TestBed.createComponent(RegistroIngresoDialog);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
