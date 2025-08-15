from django.shortcuts import render, redirect
from .models import Note
from .forms import NoteForm
from django.shortcuts import get_object_or_404

def note_list(request):
    notes = Note.objects.order_by('-upload_date')
    return render(request, 'notes/note_list.html', {'notes': notes})

def upload_note(request):
    if request.method == 'POST':
        form = NoteForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('note_list')
    else:
        form = NoteForm()
    return render(request, 'notes/upload_note.html', {'form': form})


def delete_note(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    if request.method == 'POST':
        note.delete()
        return redirect('note_list')
    # Optionally, you could render a confirmation page instead of immediate delete
